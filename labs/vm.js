/*
 * vm.js — the teaching machine for the labs.
 *
 * Not an emulator of any real processor. It models the pieces the book talks
 * about, so a reader can move them by hand:
 *
 *   Memory   physical RAM, 4-level page tables, the direct map
 *   Heap     size classes, free lists, reuse order
 *   CPU      a tiny instruction set with breakpoints and registers
 *   Kernel   credentials, a jail, and syscalls that read them
 *
 * Everything is synchronous and deterministic. A lab can snapshot and restore.
 */
(function (root) {
  'use strict';

  var PAGE = 0x1000;
  var PG_V = 1, PG_PS = 0x80;
  var DMAP = 0xffff888000000000;

  /* ---------------------------------------------------------------- */
  /* Memory                                                            */
  /* ---------------------------------------------------------------- */
  function Memory(size) {
    this.size = size || (1 << 22);              /* 4 MiB */
    this.ram = new Uint8Array(this.size);
    this.next = PAGE;
  }

  Memory.prototype.allocPage = function () {
    if (this.next + PAGE > this.size) throw new Error('out of physical memory');
    var p = this.next;
    this.next += PAGE;
    return p;
  };

  Memory.prototype.phys = function (a) {
    return a >= DMAP ? a - DMAP : a;
  };
  Memory.prototype.u32 = function (a, v) {
    var p = this.phys(a);
    if (arguments.length > 1) {
      new DataView(this.ram.buffer).setUint32(p, v >>> 0, true);
      return v;
    }
    return new DataView(this.ram.buffer).getUint32(p, true) >>> 0;
  };
  Memory.prototype.u64 = function (a, v) {
    var p = this.phys(a), dv = new DataView(this.ram.buffer);
    if (v !== undefined) {
      dv.setUint32(p, v % 0x100000000, true);
      dv.setUint32(p + 4, Math.floor(v / 0x100000000), true);
      return v;
    }
    return dv.getUint32(p, true) + dv.getUint32(p + 4, true) * 0x100000000;
  };

  Memory.prototype.newTable = function () {
    var p = this.allocPage();
    this.ram.fill(0, p, p + PAGE);
    return p;
  };

  /* map one page (or a 2 MiB large page) */
  Memory.prototype.map = function (root, va, pa, huge) {
    var levels = [this.phys(root)], shift = 39, depth = huge ? 3 : 4;
    for (var d = 0; d < depth; d++) {
      var idx = Math.floor(va / Math.pow(2, shift)) % 512;
      if (d === depth - 1) {
        this.u64(levels[d] + idx * 8, (pa & ~0xfff) | PG_V | (huge ? PG_PS : 0));
        return;
      }
      var e = this.u64(levels[d] + idx * 8);
      if (!(e & PG_V)) {
        var t = this.newTable();
        this.u64(levels[d] + idx * 8, t | PG_V);
        levels.push(t);
      } else {
        levels.push(e & ~0xfff);
      }
      shift -= 9;
    }
  };

  /* the walk: same shape as mem_walk() in a real payload */
  Memory.prototype.walk = function (root, va) {
    var t = this.phys(root), steps = [];
    for (var shift = 39; shift >= 12; shift -= 9) {
      var idx = Math.floor(va / Math.pow(2, shift)) % 512;
      var e = this.u64(t + idx * 8);
      steps.push({ level: shift, index: idx, table: t, entry: e });
      if (!(e & PG_V)) return { fault: true, steps: steps };
      if ((e & PG_PS) && shift > 12) {
        var big = Math.pow(2, shift);
        return { pa: (e & ~0xfff) + (va % big), huge: true, steps: steps };
      }
      if (shift === 12) return { pa: (e & ~0xfff) + (va % PAGE), huge: false, steps: steps };
      t = e & ~0xfff;
    }
    return { fault: true, steps: steps };
  };

  /* virtual access: walk, then read or write the physical frame */
  Memory.prototype.vread32 = function (root, va) {
    var w = this.walk(root, va);
    if (w.fault) throw new Error('unmapped address ' + this.hex(va));
    return this.u32(w.pa);
  };
  Memory.prototype.vwrite32 = function (root, va, v) {
    var w = this.walk(root, va);
    if (w.fault) throw new Error('unmapped address ' + this.hex(va));
    return this.u32(w.pa, v);
  };

  Memory.prototype.dmap = function () { return DMAP; };

  /* ---------------------------------------------------------------- */
  /* Heap: four size classes, LIFO free lists                          */
  /* ---------------------------------------------------------------- */
  var CLASSES = [16, 32, 64, 128];

  function Heap(mem) {
    this.m = mem;
    this.classes = CLASSES.map(function (size) {
      return { size: size, slots: [], free: [] };  /* slots: {id, addr, live, tag} */
    });
    this.nextId = 1;
  }

  Heap.prototype.pick = function (n) {
    for (var i = 0; i < this.classes.length; i++) {
      if (this.classes[i].size >= n) return this.classes[i];
    }
    throw new Error('allocation too large');
  };

  Heap.prototype.alloc = function (n, tag) {
    var c = this.pick(n);
    var slot;
    if (c.free.length) {
      slot = c.free.pop();                       /* LIFO: newest free is reused first */
      slot.live = true;
      slot.tag = tag || 'object';
    } else {
      slot = { id: this.nextId++, addr: this.m.allocPage(), live: true,
               tag: tag || 'object', size: c.size };
      c.slots.push(slot);
    }
    slot.size = c.size;
    return { id: slot.id, classSize: c.size, addr: slot.addr, slot: slot };
  };

  Heap.prototype.free = function (handle) {
    if (!handle || !handle.slot || !handle.slot.live) return false;
    handle.slot.live = false;                    /* the handle still points here */
    this.pick(handle.classSize).free.push(handle.slot);
    return true;
  };

  Heap.prototype.view = function () {
    return this.classes.map(function (c) {
      return {
        size: c.size,
        slots: c.slots.map(function (s) {
          return { id: s.id, live: s.live, tag: s.tag };
        }),
        free: c.free.map(function (s) { return s.id; })
      };
    });
  };

  /* ---------------------------------------------------------------- */
  /* CPU: eight registers, a small instruction set                     */
  /* ---------------------------------------------------------------- */
  function CPU() {
    this.r = [0, 0, 0, 0, 0, 0, 0, 0];
    this.zf = false;                 /* zero flag */
    this.pc = 0;
    this.program = [];
    this.halted = false;
    this.breakpoints = {};
    this.lastStop = -1;
    this.trace = [];
    this.mem = null;
  }

  CPU.prototype.load = function (program) {
    this.program = program.slice();
    this.pc = 0;
    this.r = [0, 0, 0, 0, 0, 0, 0, 0];
    this.zf = false;
    this.halted = false;
    this.trace = [];
  };

  /* Execute exactly one instruction. A breakpoint never blocks a step: that is
     how a debugger lets you move past the line you stopped on. */
  CPU.prototype.step = function () {
    if (this.halted) return 'halt';
    var ins = this.program[this.pc];
    if (!ins) { this.halted = true; return 'halt'; }

    var before = this.r.slice();
    switch (ins.op) {
      case 'mov':  this.r[ins.a] = ins.b >>> 0; break;
      case 'add':  this.r[ins.a] = (this.r[ins.a] + this.r[ins.b]) >>> 0; break;
      case 'sub':  this.r[ins.a] = (this.r[ins.a] - this.r[ins.b]) >>> 0; break;
      case 'cmp':  this.zf = (this.r[ins.a] === this.r[ins.b]); break;
      case 'jz':   if (this.zf) { this.pc = ins.to; this.record(ins, before); return 'ok'; } break;
      case 'jnz':  if (!this.zf) { this.pc = ins.to; this.record(ins, before); return 'ok'; } break;
      case 'jmp':  this.pc = ins.to; this.record(ins, before); return 'ok';
      case 'st':   if (this.mem) this.mem.u32(this.r[ins.a] + ins.off, this.r[ins.b]); break;
      case 'ld':   if (this.mem) this.r[ins.a] = this.mem.u32(this.r[ins.b] + ins.off); break;
      case 'call': this.r[7] = this.pc + 1; this.pc = ins.to; this.record(ins, before); return 'ok';
      case 'ret':  this.pc = this.r[7]; this.record(ins, before); return 'ok';
      case 'halt': this.halted = true; this.record(ins, before); return 'halt';
      default:     this.halted = true; return 'fault';
    }
    this.pc++;
    this.record(ins, before);
    return 'ok';
  };

  CPU.prototype.record = function (ins, before) {
    this.trace.push({
      pc: this.pc, op: ins.op,
      r: this.r.slice(), before: before, zf: this.zf
    });
    if (this.trace.length > 500) this.trace.shift();
  };

  /* Run until a breakpoint, a halt, or the step limit. The stop happens
     BEFORE the instruction executes, so the registers show the state before
     that instruction. A second run from the same pc continues past it. */
  CPU.prototype.run = function (limit) {
    var n = 0, max = limit || 200;
    while (n++ < max) {
      if (this.breakpoints[this.pc] && this.lastStop !== this.pc) {
        this.lastStop = this.pc;
        return 'break';
      }
      this.lastStop = -1;
      var r = this.step();
      if (r !== 'ok') return r;
    }
    return 'limit';
  };

  /* ---------------------------------------------------------------- */
  /* Kernel: credentials, a jail, and syscalls that read them          */
  /* ---------------------------------------------------------------- */
  function Kernel(mem) {
    this.m = mem;
    this.prison0 = mem.allocPage();         /* jail 0 = the root jail */
    this.cred = mem.allocPage();            /* the credential block of our process */
    mem.u32(this.prison0 + 0x00, 0);        /* pr_id */
    mem.u32(this.prison0 + 0x08, 1000);     /* jail uid */
    mem.u32(this.prison0 + 0x0c, 1000);     /* jail gid */
    mem.u32(this.cred + 0x00, 1000);        /* cr_uid  */
    mem.u32(this.cred + 0x04, 1000);        /* cr_gid  */
    mem.u32(this.cred + 0x08, 0x7);         /* security flags: mount|debug locked */
  }

  Kernel.prototype.getuid = function () { return this.m.u32(this.cred + 0x00); };
  Kernel.prototype.getgid = function () { return this.m.u32(this.cred + 0x04); };
  Kernel.prototype.flags = function () { return this.m.u32(this.cred + 0x08); };
  Kernel.prototype.canMount = function () { return (this.flags() & 0x1) === 0; };

  /* The "exploit" the reader performs by hand in the lab. */
  Kernel.prototype.write = function (addr, value) { this.m.u32(addr, value); };

  Kernel.prototype.escalate = function () {
    this.write(this.cred + 0x00, 0);        /* cr_uid  = 0 */
    this.write(this.cred + 0x04, 0);        /* cr_gid  = 0 */
    this.write(this.cred + 0x08, 0);        /* clear the security flags */
  };

  /* ---------------------------------------------------------------- */
  Memory.prototype.hex = function (v) { return '0x' + (v >>> 0).toString(16).padStart(8, '0'); };

  root.VM = {
    PAGE: PAGE, PG_V: PG_V, PG_PS: PG_PS, DMAP: DMAP,
    Memory: Memory, Heap: Heap, CPU: CPU, Kernel: Kernel,
    hex: function (v) {
      return '0x' + (v >>> 0).toString(16).padStart(v > 0xffff ? 8 : 4, '0');
    },
    hex64: function (v) {
      return '0x' + Math.floor(v / 0x100000000).toString(16).padStart(8, '0') +
             (v % 0x100000000).toString(16).padStart(8, '0');
    }
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
