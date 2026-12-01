# A. Glossary

One term, one meaning. This table fixes the terms that this book uses.

| Term | Meaning |
|---|---|
| **address space** | the range of virtual addresses that one process can use |
| **alias** | two references that point to the same memory slot |
| **ASLR** | random placement of memory regions at load time |
| **bootloader** | early code that verifies and loads the operating system |
| **broker** | a higher-privilege process that validates requests from a sandbox |
| **capability** | a fine-grained permission bit attached to a process |
| **CET** | hardware shadow stack and indirect-branch tracking |
| **CFI** | checks that restrict indirect calls to valid target functions |
| **chroot** | an operation that changes the apparent root directory of a process |
| **credential** | the kernel record that defines the identity and rights of a process |
| **dangling reference** | a pointer or handle that still refers to freed memory |
| **denormal** | a floating-point value near zero that often reveals raw pointer bits |
| **direct map** | a kernel window that maps physical memory at a fixed offset |
| **double free** | two free calls on the same memory allocation |
| **ELF** | the standard executable and linkable binary format on Unix systems |
| **fuzzer** | a tool that mutates inputs automatically to find bugs |
| **gadget** | a short instruction sequence that ends in a return or jump |
| **gid** | the numeric group identifier of a process |
| **harness** | small driver code that feeds fuzzer inputs to a target function |
| **hypervisor** | a privileged layer below the kernel that isolates operating systems |
| **ioctl** | a system call that sends device-specific commands to a driver |
| **IPC** | inter-process communication between separate address spaces |
| **jail** | a kernel structure that restricts the system view of a process |
| **jailbreak** | the removal of restrictions that stop unsigned code from running |
| **JOP** | execution by chaining instruction sequences that end in indirect jumps |
| **KASLR** | ASLR applied to kernel memory at boot time |
| **kernel space** | the privileged memory region that runs kernel code |
| **kread/kwrite** | primitives that read or write arbitrary kernel memory |
| **leak** | a disclosure of a secret address or value from the target |
| **loader** | a component that maps a binary or payload and starts execution |
| **Mach-O** | the native executable binary format on Apple operating systems |
| **MMU** | the hardware unit that translates virtual addresses to physical addresses |
| **out-of-bounds** | a read or write outside the allocated bounds of an object |
| **PAC** | a cryptographic tag that authenticates a pointer value |
| **page table** | the tree structure that maps virtual pages to physical frames |
| **page walk** | the traversal of page table levels from root to leaf |
| **panic** | an unrecoverable kernel error that halts the device |
| **payload** | code that executes after an exploit succeeds |
| **PE** | the native executable binary format on Windows |
| **persistent** | a jailbreak that survives a reboot without external help |
| **physical address** | an actual byte location in RAM |
| **primitive** | a reusable exploit capability such as leak, read, write, or control |
| **race** | a bug where concurrent threads change state between check and use |
| **reclaim** | the reuse of a freed heap slot by a controlled allocation |
| **rollback protection** | a check that rejects older signed firmware images |
| **ROM** | immutable read-only memory that holds the first boot code |
| **ROP** | execution by chaining instruction sequences that end in return |
| **sandbox** | a policy profile that limits the resources a process can access |
| **shaping** | the deliberate arrangement of heap objects before a trigger |
| **SMAP** | hardware enforcement that blocks kernel data access to user pages |
| **SMEP** | hardware enforcement that blocks kernel execution of user pages |
| **spray** | repeated allocation of objects to fill free slots in one size class |
| **stack canary** | a secret value on the stack that detects buffer overwrites |
| **syscall** | the controlled entry point from user space into kernel space |
| **tethered** | a jailbreak that requires a computer to re-run after each reboot |
| **type confusion** | a bug that interprets memory of one type as another type |
| **uid** | the numeric user identifier of a process |
| **use-after-free** | access to memory after the allocator releases it |
| **user space** | the unprivileged memory region that runs normal applications |
| **virtual address** | an address that a process uses before MMU translation |
| **vnode** | the kernel representation of an open file or directory |
| **W^X** | a memory policy that forbids writable and executable permissions together |
| **copy-on-write** | a mapping where a write creates a private copy for one process |
| **code cave** | free bytes in a code page where a patch places new instructions |
| **watchpoint** | a debug trigger that stops on a read or a write to an address |
| **rollback** | restoring the original bytes of a patch |
| **restore** | putting a value back to what it was |
| **offset table** | the record of offsets, with build and source |
| **jailbreak chain** | the ordered stages that turn a bug into owner code |

Vendor code can use different names. For example, `prison` in code maps to `jail` here.
