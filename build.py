#!/usr/bin/env python3
"""
build.py — single source of truth for Jailbreak From Scratch.

Generates:
  en/ and ko/ chapter outlines, appendices, glossary, style guide, sidebars.

Run with --check to run the automated STE and integrity linter:
  python3 build.py --check
"""
import glob
import os
import re
import sys

EN, KO = "en", "ko"

# --------------------------------------------------------------- chapters ---
# Every chapter has:
#   file, en{title, purpose, sections, prereq, gate}, ko{...}
CHAPTERS = [
# --------------------------------------------------------------- part 0 -----
dict(file="ch00-01-what-is-jailbreak.md",
 en=dict(title="0.1 What jailbreaking is",
  purpose="This chapter defines jailbreaking and separates it from related terms.",
  sections=[
    "Jailbreaking removes the restrictions that stop unsigned code.",
    "Rooting, custom firmware, and homebrew differ from jailbreaking.",
    "Jailbreaking is not a settings change and not an account attack.",
    "Owners, researchers, and archivists jailbreak devices for different reasons.",
    "A tethered jailbreak requires a computer at each boot.",
    "A persistent jailbreak survives a reboot without a computer."],
  prereq=[],
  gate=[
    "Define jailbreaking in one sentence.",
    "Name two terms that people confuse with jailbreaking.",
    "State the difference between a tethered jailbreak and a persistent jailbreak."]),
 ko=dict(title="0.1 탈옥이란 무엇인가",
  purpose="이 장은 탈옥을 정의하고 인접 용어와 구분한다.",
  sections=[
    "탈옥은 서명되지 않은 코드를 막는 제한을 제거한다.",
    "루팅, 커스텀 펌웨어, 홈브루는 탈옥과 다르다.",
    "탈옥은 설정 변경이 아니며 계정 공격도 아니다.",
    "소유자, 연구자, 아카이브 담당자는 서로 다른 이유로 기기를 탈옥한다.",
    "테더드 탈옥은 매 부팅마다 컴퓨터를 필요로 한다.",
    "영구 탈옥은 컴퓨터 없이 재부팅을 넘긴다."],
  prereq=[],
  gate=[
    "탈옥을 한 문장으로 정의한다.",
    "탈옥과 혼동되는 용어 두 개를 말한다.",
    "테더드 탈옥과 영구 탈옥의 차이를 설명한다."])),

dict(file="ch00-02-trust-chain.md",
 en=dict(title="0.2 The trust chain and defense layers",
  purpose="This chapter maps what a device trusts and what each layer defends.",
  sections=[
    "Boot starts in immutable ROM and ends in user space.",
    "Each boot stage verifies the signature of the next stage.",
    "Rollback protection stops an old, signed image from loading.",
    "W^X, ASLR, and stack canaries defend code at run time.",
    "A hypervisor adds one privilege boundary below the kernel.",
    "Processes, jails, and sandboxes isolate programs from each other.",
    "Defense costs performance, so no layer closes every path."],
  prereq=[],
  gate=[
    "Draw the boot chain of a device that you own.",
    "Name one attack that W^X stops and one attack that W^X does not stop.",
    "Explain why performance limits defense design."]),
 ko=dict(title="0.2 신뢰 사슬과 방어 계층",
  purpose="이 장은 기기가 무엇을 신뢰하고 각 계층이 무엇을 방어하는지 정리한다.",
  sections=[
    "부팅은 불변 ROM에서 시작해 유저 공간에서 끝난다.",
    "각 부팅 단계는 다음 단계의 서명을 검증한다.",
    "롤백 방지는 서명된 구버전 이미지의 로드를 막는다.",
    "W^X, ASLR, 스택 카나리는 실행 시점에 코드를 방어한다.",
    "하이퍼바이저는 커널 아래에 권한 경계를 하나 더 둔다.",
    "프로세스, 감옥, 샌드박스는 프로그램을 서로 격리한다.",
    "방어에는 성능 비용이 따르므로 모든 경로를 닫는 계층은 없다."],
  prereq=[],
  gate=[
    "소유한 기기 하나의 부팅 사슬을 그린다.",
    "W^X가 막는 공격 하나와 막지 못하는 공격 하나를 말한다.",
    "성능 제약이 방어 설계를 제한하는 이유를 설명한다."])),

dict(file="ch00-03-scope-law-ethics.md",
 en=dict(title="0.3 Scope, law, and ethics",
  purpose="This chapter sets the boundaries of this book and of your research.",
  sections=[
    "Test only devices that you own or have permission to test.",
    "Law and contract differ. Breaking a warranty is not a crime.",
    "Laws differ by country. This book gives no legal advice.",
    "Coordinate disclosure with the vendor before you publish a finding.",
    "Do not access another person's device, account, or service.",
    "This book omits exploit procedures for specific products."],
  prereq=[],
  gate=[
    "State the single permission rule that applies to every exercise.",
    "List three actions that this book excludes.",
    "State the disclosure step that comes before publication."]),
 ko=dict(title="0.3 범위, 법, 윤리",
  purpose="이 장은 이 책과 연구 활동의 경계를 정한다.",
  sections=[
    "소유했거나 시험 허가를 받은 기기만 시험한다.",
    "법과 계약은 다르다. 보증 위반은 범죄가 아니다.",
    "법률은 국가마다 다르다. 이 책은 법률 자문을 제공하지 않는다.",
    "발견 사항을 공개하기 전에 벤더와 조율한다.",
    "타인의 기기, 계정, 서비스에는 접근하지 않는다.",
    "이 책은 특정 제품의 익스플로잇 절차를 다루지 않는다."],
  prereq=[],
  gate=[
    "모든 실습에 적용되는 단일 허가 원칙을 말한다.",
    "이 책이 제외하는 행위 세 가지를 나열한다.",
    "공개 전에 거쳐야 하는 조율 단계를 말한다."])),

# --------------------------------------------------------------- part I -----
dict(file="ch01-01-privilege.md", lab="labs/address.html",
 en=dict(title="1.1 Privilege levels and address spaces",
  purpose="This chapter separates privilege from address and shows how the MMU translates addresses.",
  sections=[
    "Kernel code runs in ring 0. User code runs in ring 3.",
    "ARM names the same levels EL1 and EL0.",
    "The page table translates a virtual address to a physical address.",
    "A page walk reads four levels: PML4, PDPT, PD, and PT.",
    "A large page maps megabytes in one table entry.",
    "The direct map exposes physical memory at a fixed kernel offset.",
    "SMAP and SMEP block kernel access to user memory."],
  prereq=["ch00-02-trust-chain.md"],
  gate=[
    "Complete one four-level page walk by hand.",
    "State the purpose of the direct map.",
    "Explain why a user process cannot read kernel memory."]),
 ko=dict(title="1.1 권한 수준과 주소 공간",
  purpose="이 장은 권한과 주소를 분리하고 MMU의 주소 번역 과정을 설명한다.",
  sections=[
    "커널 코드는 링 0에서 실행하고 유저 코드는 링 3에서 실행한다.",
    "ARM은 같은 수준을 EL1과 EL0으로 부른다.",
    "페이지 테이블은 가상 주소를 물리 주소로 번역한다.",
    "페이지 워크는 PML4, PDPT, PD, PT 네 단계를 읽는다.",
    "큰 페이지는 테이블 항목 하나로 메가바이트 단위를 매핑한다.",
    "직접 매핑은 물리 메모리를 고정된 커널 오프셋에 노출한다.",
    "SMAP과 SMEP는 커널이 유저 메모리에 접근하는 일을 막는다."],
  prereq=["ch00-02-trust-chain.md"],
  gate=[
    "가상 주소 하나로 4단계 페이지 워크를 손으로 수행한다.",
    "직접 매핑의 목적을 말한다.",
    "유저 프로세스가 커널 메모리를 읽지 못하는 이유를 설명한다."])),

dict(file="ch01-02-os-internals.md", lab="labs/process.html",
 en=dict(title="1.2 Processes, credentials, and isolation",
  purpose="This chapter shows what the kernel stores for a process and where isolation boundaries sit.",
  sections=[
    "A process holds one execution context and its own address space.",
    "The kernel stores credentials: uid, gid, and capability bits.",
    "chroot, jails, and sandbox profiles define isolation boundaries.",
    "A syscall transfers control from user space to kernel space.",
    "The kernel validates syscall arguments at entry.",
    "The kernel frees an object when its reference count reaches zero."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "Name the credential fields that control process permissions.",
    "Name the point where the kernel validates a syscall argument.",
    "State the difference between a jail and a sandbox in two sentences."]),
 ko=dict(title="1.2 프로세스, 자격, 격리",
  purpose="이 장은 커널이 프로세스별로 저장하는 정보와 격리 경계의 위치를 설명한다.",
  sections=[
    "프로세스는 실행 문맥과 독립된 주소 공간을 가진다.",
    "커널은 uid, gid, capability 비트 같은 자격을 저장한다.",
    "chroot, 감옥, 샌드박스 프로필은 격리 경계를 정의한다.",
    "syscall은 유저 공간에서 커널 공간으로 제어를 넘긴다.",
    "커널은 진입 시점에 syscall 인자를 검증한다.",
    "커널은 참조 카운트가 0에 도달할 때 객체를 해제한다."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "프로세스 권한을 결정하는 자격 필드를 말한다.",
    "커널이 syscall 인자를 검증하는 지점을 말한다.",
    "감옥과 샌드박스의 차이를 두 문장으로 설명한다."])),

dict(file="ch01-03-binary-formats.md", lab="labs/rva.html",
 en=dict(title="1.3 Binary formats and code signing",
  purpose="This chapter shows how a loader validates an executable and maps it into memory.",
  sections=[
    "ELF, Mach-O, and PE headers describe memory segments.",
    "Dynamic linking resolves external symbols at load time.",
    "A code signature protects a hash of the binary content.",
    "An encrypted update package adds a decryption key layer.",
    "The loader checks the signature and skips unchecked metadata.",
    "A file offset maps to a virtual address at load time."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "State what a code signature verifies and what it ignores.",
    "Name one part of a binary that a loader skips.",
    "Convert one file offset to a loaded virtual address."]),
 ko=dict(title="1.3 바이너리 형식과 코드 서명",
  purpose="이 장은 로더가 실행 파일을 검증하고 메모리에 매핑하는 방식을 설명한다.",
  sections=[
    "ELF, Mach-O, PE 헤더는 메모리 세그먼트를 기술한다.",
    "동적 링킹은 로드 시점에 외부 심볼을 해결한다.",
    "코드 서명은 바이너리 내용의 해시를 보호한다.",
    "암호화된 업데이트 패키지는 복호화 키 계층을 하나 더 둔다.",
    "로더는 서명을 검사하고 검사 대상 밖의 메타데이터는 건너뛴다.",
    "파일 오프셋은 로드 시점에 가상 주소로 대응한다."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "코드 서명이 검증하는 대상과 무시하는 대상을 말한다.",
    "로더가 검증을 건너뛰는 바이너리 영역 하나를 말한다.",
    "파일 오프셋 하나를 로드된 가상 주소로 변환한다."])),

dict(file="ch01-04-reverse-engineering.md", lab="labs/assembly.html",
 en=dict(title="1.4 How to read assembly",
  purpose="This chapter gives a step-by-step method for reading disassembly.",
  sections=[
    "Registers pass function arguments on x86-64 and ARM64.",
    "A call instruction pushes the return address onto the stack.",
    "A function prologue saves registers and allocates a stack frame.",
    "Compiler optimization reorders instructions and removes dead code.",
    "Load a binary in a disassembler, list functions, and rename symbols.",
    "Compare a binary before and after a patch to find the fix."],
  prereq=["ch01-03-binary-formats.md"],
  gate=[
    "Read one disassembled function and state its output.",
    "Find every caller of one target function.",
    "Identify the security check that a patch adds."]),
 ko=dict(title="1.4 어셈블리를 읽는 법",
  purpose="이 장은 디스어셈블리를 단계별로 읽는 방법을 제시한다.",
  sections=[
    "x86-64와 ARM64에서는 레지스터가 함수 인자를 전달한다.",
    "call 명령은 반환 주소를 스택에 저장한다.",
    "함수 프롤로그는 레지스터를 보존하고 스택 프레임을 할당한다.",
    "컴파일러 최적화는 명령 순서를 바꾸고 불필요한 코드를 제거한다.",
    "디스어셈블러에 바이너리를 올리고 함수를 나열해 심볼 이름을 붙인다.",
    "패치 전후 바이너리를 비교해 수정 지점을 찾는다."],
  prereq=["ch01-03-binary-formats.md"],
  gate=[
    "디스어셈블리 함수 하나를 읽고 결과를 말한다.",
    "대상 함수 하나를 호출하는 위치를 모두 찾는다.",
    "패치가 추가한 보안 검사를 식별한다."])),

# -------------------------------------------------------------- part II -----
dict(file="ch01-05-dynamic-debugging.md", lab="labs/debugger.html",
 en=dict(title="1.5 Dynamic debugging and runtime observation",
  purpose="This chapter shows how to observe a running target with a debugger instead of reading dead code.",
  sections=[
    "Attach gdb or lldb to a live process. The debugger stops the target.",
    "A breakpoint halts execution at an address you choose.",
    "Step one instruction at a time to see what the CPU actually does.",
    "Read registers and memory at the stop point. This is ground truth.",
    "Use a hardware watchpoint to catch writes to one address.",
    "Record a reproducible failure inside the debugger. Do not guess.",
    "Build a lab snapshot you can return to in one command."],
  prereq=["ch01-04-reverse-engineering.md"],
  gate=[
    "Set a breakpoint at a chosen address and stop there.",
    "Step through ten instructions and log register changes.",
    "Set a watchpoint on one address and capture the write.",
    "Restore a saved snapshot in one command."]),
 ko=dict(title="1.5 동적 디버깅과 런타임 관찰",
  purpose="이 장은 죽은 코드가 아니라 실행 중인 대상을 디버거로 관찰한다.",
  sections=[
    "실행 중인 프로세스에 gdb나 lldb를 붙인다. 디버거가 대상을 멈춘다.",
    "브레이크포인트는 지정 주소에서 실행을 멈춘다.",
    "명령 한 개씩 진행해 CPU가 실제로 하는 일을 본다.",
    "멈춘 지점에서 레지스터와 메모리를 읽는다. 이것이 실측값이다.",
    "하드웨어 워치포인트로 한 주소의 쓰기를 잡는다.",
    "디버거 안에서 재현되는 실패를 기록한다. 추측하지 않는다.",
    "한 명령으로 돌아갈 스냅숏을 만든다."],
  prereq=["ch01-04-reverse-engineering.md"],
  gate=[
    "지정 주소에 브레이크포인트를 걸고 그 지점에 멈춘다.",
    "명령 열 개를 진행하며 레지스터 변화를 기록한다.",
    "주소 하나에 워치포인트를 걸어 쓰기를 포착한다.",
    "저장한 스냅숏으로 한 명령에 복귀한다."])),
# -------------------------------------------------------------- part II -----
dict(file="ch02-01-vulnerability-classes.md",
 en=dict(title="2.1 Classes of vulnerability",
  purpose="This chapter defines each vulnerability class so later chapters use consistent names.",
  sections=[
    "Out-of-bounds access reads or writes past an object boundary.",
    "Use-after-free accesses memory after the allocator frees it.",
    "A double free releases the same allocation twice.",
    "Type confusion treats one data type as another data type.",
    "An integer operation can overflow, truncate, or flip sign.",
    "Uninitialized memory retains old bytes from earlier use.",
    "A race changes shared state between a check and a use."],
  prereq=["ch01-02-os-internals.md"],
  gate=[
    "Match one public advisory to each vulnerability class.",
    "State the difference between use-after-free and double free.",
    "Identify the class that a dangling reference causes."]),
 ko=dict(title="2.1 취약점의 분류",
  purpose="이 장은 이후 장에서 일관된 이름을 쓰도록 취약점 분류를 정의한다.",
  sections=[
    "범위 밖 접근은 객체 경계를 넘어 읽거나 쓴다.",
    "use-after-free는 할당자가 해제한 메모리에 접근한다.",
    "이중 해제는 같은 할당을 두 번 해제한다.",
    "타입 혼동은 한 데이터 타입을 다른 타입으로 다룬다.",
    "정수 연산은 오버플로, 잘림, 부호 반전을 일으킬 수 있다.",
    "초기화되지 않은 메모리는 이전 사용의 바이트를 유지한다.",
    "레이스는 검사와 사용 사이에 공유 상태를 바꾼다."],
  prereq=["ch01-02-os-internals.md"],
  gate=[
    "공개 보안 공지 하나씩을 각 취약점 분류에 연결한다.",
    "use-after-free와 이중 해제의 차이를 말한다.",
    "댕글링 참조가 일으키는 취약점 분류를 식별한다."])),

dict(file="ch02-02-attack-surface.md", lab="labs/surface.html",
 en=dict(title="2.2 How to map the attack surface",
  purpose="This chapter builds a map of every input a device accepts and who can reach it.",
  sections=[
    "Parsers process untrusted files, images, media, and network packets.",
    "IPC brokers mediate requests between processes.",
    "Trust boundaries often fail at IPC brokers.",
    "An ioctl handler can miss an input check.",
    "Web content reaches the JavaScript engine and DOM bindings.",
    "Boot, update, and recovery paths run with high privilege.",
    "Rank each surface by reachability, privilege, and input control."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "Draw the attack surface map of one device that you own.",
    "Name the highest-privilege parser in that map.",
    "Choose the first surface to test and justify your choice."]),
 ko=dict(title="2.2 공격 표면을 그리는 법",
  purpose="이 장은 기기가 받는 입력과 도달 경로를 지도로 정리한다.",
  sections=[
    "파서는 신뢰할 수 없는 파일, 이미지, 미디어, 패킷을 처리한다.",
    "IPC 브로커는 프로세스 사이의 요청을 중재한다.",
    "신뢰 경계는 IPC 브로커에서 자주 무너진다.",
    "ioctl 핸들러는 입력 검사를 누락할 수 있다.",
    "웹 콘텐츠는 자바스크립트 엔진과 DOM 바인딩에 도달한다.",
    "부팅, 업데이트, 복구 경로는 높은 권한으로 실행한다.",
    "도달성, 권한, 입력 통제 기준으로 각 표면에 우선순위를 매긴다."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "소유한 기기 하나의 공격 표면 지도를 그린다.",
    "지도에서 가장 권한이 높은 파서를 말한다.",
    "먼저 시험할 표면을 고르고 이유를 설명한다."])),

dict(file="ch02-03-fuzzing-diffing.md", lab="labs/fuzzing.html",
 en=dict(title="2.3 Fuzzing and patch diffing",
  purpose="This chapter shows two methods to find bugs: fuzzing inputs and reading fixes.",
  sections=[
    "A coverage-guided fuzzer mutates inputs to reach new code paths.",
    "AFL++, libFuzzer, and honggfuzz serve as standard fuzzers.",
    "A harness separates fixed setup from fuzzer-controlled input bytes.",
    "Triage groups crashes by root cause, reproducibility, and reachability.",
    "A patch diff shows the buggy condition and its regression test.",
    "Public regression corpora let you test many known bugs quickly."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "Write one fuzzing harness for a small parser.",
    "Group five crashes into unique root causes.",
    "Recover a trigger condition from one public patch commit."]),
 ko=dict(title="2.3 퍼징과 패치 디핑",
  purpose="이 장은 입력 퍼징과 패치 분석이라는 두 가지 버그 탐색법을 설명한다.",
  sections=[
    "커버리지 기반 퍼저는 새 코드 경로에 닿도록 입력을 변형한다.",
    "AFL++, libFuzzer, honggfuzz를 표준 퍼저로 사용한다.",
    "하네스는 고정 초기화와 퍼저가 제어하는 입력 바이트를 분리한다.",
    "트리아지는 크래시를 원인, 재현성, 도달성으로 분류한다.",
    "패치 디핑은 취약 조건과 함께 배포된 회귀 테스트를 보여준다.",
    "공개 회귀 테스트 코퍼스로 알려진 버그를 대량 점검한다."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "작은 파서 하나에 대한 퍼징 하네스를 작성한다.",
    "크래시 다섯 개를 고유 원인별로 묶는다.",
    "공개 패치 커밋 하나에서 트리거 조건을 복원한다."])),

dict(file="ch02-04-crash-to-primitive.md", lab="labs/crash.html",
 en=dict(title="2.4 From crash to primitive",
  purpose="This chapter classifies a crash and defines the ladder from fault to control.",
  sections=[
    "Classify each crash as a read fault, write fault, or execute fault.",
    "Identify which registers and memory bytes your input controls.",
    "A deterministic bug runs reliably. A probabilistic bug requires statistics.",
    "A crash proves a missing patch. It does not prove exploitability.",
    "A clean run proves nothing if the oracle cannot detect the bug.",
    "The primitive ladder runs leak, read, write, and control.",
    "Follow a fixed diagnostic order when an exploit stalls."],
  prereq=["ch02-03-fuzzing-diffing.md"],
  gate=[
    "Classify one crash by fault type and controlled values.",
    "Explain why a clean run can still hide a bug.",
    "Name the four stages of the primitive ladder."]),
 ko=dict(title="2.4 크래시에서 프리미티브까지",
  purpose="이 장은 크래시를 분류하고 오류에서 제어까지의 단계를 정의한다.",
  sections=[
    "크래시를 읽기 오류, 쓰기 오류, 실행 오류로 분류한다.",
    "입력이 통제하는 레지스터와 메모리 바이트를 식별한다.",
    "결정적 버그는 안정적으로 재현한다. 확률적 버그는 통계가 필요하다.",
    "크래시는 패치 누락을 증명하지만 익스플로잇 가능성은 증명하지 않는다.",
    "오라클이 감지하지 못하는 버그에서는 무오류 실행이 아무것도 증명하지 않는다.",
    "프리미티브 사다리는 유출, 읽기, 쓰기, 제어 순서다.",
    "익스플로잇이 막힐 때 따를 진단 순서를 고정한다."],
  prereq=["ch02-03-fuzzing-diffing.md"],
  gate=[
    "크래시 하나를 오류 유형과 통제 값으로 분류한다.",
    "무오류 실행이 버그를 숨길 수 있는 이유를 설명한다.",
    "프리미티브 사다리의 네 단계를 말한다."])),

# ------------------------------------------------------------- part III -----
dict(file="ch02-05-hardware-physical-surface.md", lab="labs/hardware.html",
 en=dict(title="2.5 Hardware and physical attack surface",
  purpose="This chapter opens the physical layer: debug ports, flash dumps, and fault injection.",
  sections=[
    "A debug header (UART, JTAG, SWD) exposes boot logs and sometimes a shell.",
    "An external flash programmer reads the raw contents of a chip.",
    "A bus sniffer decodes SPI, I2C, or NAND traffic between a chip and the host.",
    "Power or clock glitching makes a target skip a check at one instruction.",
    "Electromagnetic fault injection shifts the same result without contact.",
    "Physical access often beats software defense, but misuse damages hardware.",
    "Map the parts of a device that you can touch without opening the case."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "Identify a debug header on a board and capture boot logs.",
    "Dump one flash chip and list its partitions.",
    "Name one fault-injection technique and what it skips.",
    "State the hardware risk of each method."]),
 ko=dict(title="2.5 하드웨어·물리 공격 표면",
  purpose="이 장은 디버그 포트, 플래시 덤프, 결함 주입이라는 물리 계층을 다룬다.",
  sections=[
    "디버그 헤더(UART, JTAG, SWD)는 부트 로그와 셸을 노출한다.",
    "외부 플래시 프로그래머는 칩의 원시 내용을 읽는다.",
    "버스 스니퍼는 칩과 호스트 사이의 SPI, I2C, NAND 트래픽을 해석한다.",
    "전원 또는 클럭 글리치는 한 명령에서 검사를 건너뛰게 만든다.",
    "전자기 결함 주입은 접촉 없이 같은 결과를 낸다.",
    "물리 접근은 소프트웨어 방어를 능가하지만 하드웨어를 손상시킨다.",
    "케이스를 열지 않고 닿을 수 있는 부분을 먼저 지도로 그린다."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "보드의 디버그 헤더를 찾아 부트 로그를 캡처한다.",
    "플래시 칩 하나를 덤프해 파티션을 나열한다.",
    "결함 주입 기법 하나와 그것이 건너뛰는 검사를 말한다.",
    "각 방법의 하드웨어 위험을 말한다."])),
# ------------------------------------------------------------- part III -----
dict(file="ch03-01-heap.md", lab="labs/heap.html",
 en=dict(title="3.1 Heap layout and shaping",
  purpose="This chapter shows how an allocator places objects and how you arrange them.",
  sections=[
    "An allocator groups allocations into size classes.",
    "A free list links the free slots inside one size class.",
    "A spray allocates many objects of the same size class.",
    "The next same-class allocation reuses the most recent freed slot.",
    "Heap shaping places victim and filler objects in a predictable order.",
    "An isolated allocator separates types, so shaping stays inside one partition.",
    "A failed shape produces stale values or a silent miss."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "Define a size class in one sentence.",
    "Diagram a heap shape that places one victim between two fillers.",
    "Name two symptoms of a failed heap shape."]),
 ko=dict(title="3.1 힙 배치와 셰이핑",
  purpose="이 장은 할당자의 객체 배치 방식과 힙 셰이핑 기법을 설명한다.",
  sections=[
    "할당자는 할당 요청을 크기 클래스로 묶는다.",
    "free list는 한 크기 클래스 안의 빈 슬롯을 연결한다.",
    "스프레이는 같은 크기 클래스의 객체를 다수 할당한다.",
    "같은 클래스의 다음 할당은 방금 해제된 슬롯을 재사용한다.",
    "힙 셰이핑은 표적 객체와 필러 객체를 예측 가능한 순서로 배치한다.",
    "격리 할당자는 타입을 분리하므로 같은 파티션 안에서만 셰이핑한다.",
    "셰이핑이 실패하면 오래된 값이 나오거나 아무 반응이 없다."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "크기 클래스를 한 문장으로 정의한다.",
    "표적 객체 하나를 필러 둘 사이에 두는 힙 배치를 그린다.",
    "힙 셰이핑 실패의 증상 두 가지를 말한다."])),

dict(file="ch03-02-uaf-alias.md",
 en=dict(title="3.2 From use-after-free to type confusion",
  purpose="This chapter turns a dangling reference into a read-write primitive.",
  sections=[
    "A dangling reference points to memory that the allocator freed.",
    "A spray reclaims the freed slot with a controlled object.",
    "A same-type reclaim exposes logical fields of the new object.",
    "A cross-type reclaim can expose raw pointers and internal fields.",
    "Promote an alias by confirming one read and one write.",
    "Map each exposed property to its byte offset in the object.",
    "Switch to cross-type reclaim when same-type reclaim yields no pointers."],
  prereq=["ch03-01-heap.md"],
  gate=[
    "Name the two reclaim strategies.",
    "Explain why a same-type alias cannot expose raw addresses.",
    "Promote one alias into a confirmed read-write pair."]),
 ko=dict(title="3.2 use-after-free에서 타입 혼동까지",
  purpose="이 장은 댕글링 참조를 읽기-쓰기 프리미티브로 전환한다.",
  sections=[
    "댕글링 참조는 할당자가 해제한 메모리를 가리킨다.",
    "스프레이는 통제 가능한 객체로 해제된 슬롯을 재할당한다.",
    "same-type 재할당은 새 객체의 논리 필드를 노출한다.",
    "cross-type 재할당은 원시 포인터와 내부 필드를 노출할 수 있다.",
    "읽기 하나와 쓰기 하나를 확인해 별칭을 승격한다.",
    "노출된 각 속성을 객체 내부의 바이트 오프셋에 대응한다.",
    "same-type 재할당에서 포인터가 나오지 않으면 cross-type 재할당을 찾는다."],
  prereq=["ch03-01-heap.md"],
  gate=[
    "재할당 전략 두 가지를 말한다.",
    "same-type 별칭이 원시 주소를 노출하지 못하는 이유를 설명한다.",
    "별칭 하나를 검증된 읽기-쓰기 쌍으로 승격한다."])),

dict(file="ch03-03-info-leak.md", lab="labs/leak.html",
 en=dict(title="3.3 Information leaks and ASLR defeat",
  purpose="This chapter shows how to recover addresses that ASLR hides.",
  sections=[
    "Read a leaked pointer as an integer or as a floating-point double.",
    "A 48-bit pointer read as a double appears as a denormal near zero.",
    "Compute module and heap bases from one leaked address and a known offset.",
    "A partial overwrite changes only the low bytes of a stored pointer.",
    "Timing, error strings, and uninitialized buffers act as leak channels.",
    "When a direct leak does not exist, use a side channel."],
  prereq=["ch03-02-uaf-alias.md"],
  gate=[
    "Explain why a pointer read as a double looks like a denormal.",
    "Derive a module base from one leaked pointer and one offset.",
    "List three distinct leak channels."]),
 ko=dict(title="3.3 정보 유출과 ASLR 무력화",
  purpose="이 장은 ASLR이 숨긴 주소를 복원하는 방법을 설명한다.",
  sections=[
    "유출된 포인터를 정수나 부동소수점 double로 읽는다.",
    "48비트 포인터를 double로 읽으면 0에 가까운 denormal로 나타난다.",
    "유출된 주소 하나와 알려진 오프셋으로 모듈과 힙의 베이스를 계산한다.",
    "부분 덮어쓰기는 저장된 포인터의 하위 바이트만 바꾼다.",
    "타이밍, 오류 문자열, 초기화되지 않은 버퍼가 유출 채널이 된다.",
    "직접 유출이 없으면 부채널을 사용한다."],
  prereq=["ch03-02-uaf-alias.md"],
  gate=[
    "double로 읽은 포인터가 denormal로 보이는 이유를 설명한다.",
    "유출 포인터 하나와 오프셋 하나로 모듈 베이스를 계산한다.",
    "서로 다른 유출 채널 세 가지를 나열한다."])),

dict(file="ch03-04-control-flow.md", lab="labs/rop.html",
 en=dict(title="3.4 Control-flow hijack and its defenses",
  purpose="This chapter turns a write primitive into code execution under modern defenses.",
  sections=[
    "Overwrite a stack return address or a heap function pointer.",
    "ROP chains short instruction sequences that end in a return.",
    "JOP chains sequences that end in an indirect jump.",
    "CFI restricts indirect calls to valid target functions.",
    "PAC authenticates pointers with cryptographic tags. CET protects return addresses.",
    "Data-only attacks change program behavior without redirecting control flow.",
    "Without a JIT compiler, execute existing code instead of writing shellcode."],
  prereq=["ch03-03-info-leak.md"],
  gate=[
    "Chain three gadgets to perform one register-to-memory write.",
    "State what CFI blocks and what PAC blocks.",
    "Explain how a disabled JIT changes the execution plan."]),
 ko=dict(title="3.4 제어 흐름 탈취와 방어",
  purpose="이 장은 현대 방어 기법 아래에서 쓰기 프리미티브를 코드 실행으로 바꾼다.",
  sections=[
    "스택의 반환 주소나 힙의 함수 포인터를 덮어쓴다.",
    "ROP는 return으로 끝나는 짧은 명령열을 연결한다.",
    "JOP는 간접 분기로 끝나는 명령열을 연결한다.",
    "CFI는 간접 호출을 허용된 대상 함수로 제한한다.",
    "PAC는 암호화 태그로 포인터를 인증한다. CET는 반환 주소를 보호한다.",
    "데이터 지향 공격은 제어 흐름을 바꾸지 않고 프로그램 동작을 바꾼다.",
    "JIT 컴파일러가 없으면 셸코드를 쓰지 않고 기존 코드를 실행한다."],
  prereq=["ch03-03-info-leak.md"],
  gate=[
    "가젯 세 개를 연결해 레지스터 값을 메모리에 쓰는 체인을 만든다.",
    "CFI가 막는 것과 PAC가 막는 것을 말한다.",
    "JIT가 꺼졌을 때 실행 계획이 어떻게 바뀌는지 설명한다."])),

dict(file="ch03-05-sandbox-escape.md",
 en=dict(title="3.5 How to escape a sandbox",
  purpose="This chapter shows how code leaves a restricted process.",
  sections=[
    "A broker validates every privileged request from a sandboxed process.",
    "The broker runs with more privilege than the sandboxed process.",
    "Target either the broker code or a resource that the broker trusts.",
    "Syscalls, ioctls, and shared memory expose kernel interfaces from a sandbox.",
    "Filesystems and system services also form escape paths.",
    "A sandbox escape grants an unsandboxed user process, not kernel privilege."],
  prereq=["ch01-02-os-internals.md", "ch02-02-attack-surface.md"],
  gate=[
    "Name the two main targets of a sandbox escape.",
    "List three interfaces that reach the kernel from a sandbox.",
    "State what a sandbox escape grants and what it does not grant."]),
 ko=dict(title="3.5 샌드박스를 탈출하는 법",
  purpose="이 장은 제한된 프로세스에서 빠져나오는 경로를 설명한다.",
  sections=[
    "브로커는 샌드박스 프로세스의 권한 요청을 모두 검증한다.",
    "브로커는 샌드박스 프로세스보다 높은 권한으로 실행한다.",
    "브로커 코드 자체나 브로커가 신뢰하는 자원을 표적으로 삼는다.",
    "syscall, ioctl, 공유 메모리는 샌드박스에서 커널 인터페이스를 노출한다.",
    "파일시스템과 시스템 서비스도 탈출 경로가 된다.",
    "샌드박스 탈출은 비격리 유저 프로세스를 얻는 일이며 커널 권한은 아니다."],
  prereq=["ch01-02-os-internals.md", "ch02-02-attack-surface.md"],
  gate=[
    "샌드박스 탈출의 주요 표적 두 가지를 말한다.",
    "샌드박스에서 커널에 도달하는 인터페이스 세 가지를 나열한다.",
    "샌드박스 탈출이 주는 권한과 주지 않는 권한을 말한다."])),

# -------------------------------------------------------------- part IV -----
dict(file="ch04-01-kernel-basics.md", lab="labs/offsets.html",
 en=dict(title="4.1 Kernel exploitation basics",
  purpose="This chapter moves execution into kernel space and lists the new constraints.",
  sections=[
    "Kernel space maps physical memory through the direct map.",
    "KASLR randomizes the kernel load base at each boot.",
    "Kernel memory access requires a base leak and a valid address walk.",
    "Kernel structure offsets change between builds. Measure and record each one.",
    "The kernel heap has tight limits. An oversized spray panics the device.",
    "A bad kernel write panics the device. Plan for one attempt per boot."],
  prereq=["ch01-01-privilege.md", "ch03-03-info-leak.md"],
  gate=[
    "List three constraints that change when you enter kernel space.",
    "Compute a kernel base from one leaked kernel pointer.",
    "Explain why kernel sprays stay smaller than user space sprays."]),
 ko=dict(title="4.1 커널 익스플로잇 기초",
  purpose="이 장은 커널 공간으로 단계를 옮기고 새로 생기는 제약을 정리한다.",
  sections=[
    "커널 공간은 직접 매핑을 통해 물리 메모리를 매핑한다.",
    "KASLR은 매 부팅마다 커널 로드 베이스를 무작위로 배치한다.",
    "커널 메모리 접근에는 베이스 유출과 유효한 주소 워크가 필요하다.",
    "커널 구조체 오프셋은 빌드마다 바뀐다. 각 값을 측정해 기록한다.",
    "커널 힙은 여유가 작다. 과도한 스프레이는 기기에 패닉을 일으킨다.",
    "잘못된 커널 쓰기는 기기에 패닉을 일으킨다. 부팅당 한 번 시도를 전제한다."],
  prereq=["ch01-01-privilege.md", "ch03-03-info-leak.md"],
  gate=[
    "커널 공간에 진입할 때 달라지는 제약 세 가지를 나열한다.",
    "유출된 커널 포인터 하나로 커널 베이스를 계산한다.",
    "커널 스프레이가 유저 공간 스프레이보다 작아야 하는 이유를 설명한다."])),

dict(file="ch04-02-privilege-escalation.md", lab="labs/credentials.html",
 en=dict(title="4.2 How to escalate privilege",
  purpose="This chapter shows how kernel writes raise a process to full privilege.",
  sections=[
    "Process credentials live inside kernel structures.",
    "Set uid and gid to zero in the structure that kernel checks read.",
    "Leave a jail by updating the root vnode to the real root.",
    "Clear security flags that block mount or debug operations.",
    "Disable signature verification at the verifier function, not on disk.",
    "Patch only the fields that your goal requires.",
    "Confirm escalation with a syscall instead of an assumption."],
  prereq=["ch04-01-kernel-basics.md"],
  gate=[
    "Name the four standard kernel patches for privilege escalation.",
    "State which check each patch removes.",
    "Verify an escalation with one syscall check."]),
 ko=dict(title="4.2 권한을 상승시키는 법",
  purpose="이 장은 커널 쓰기로 프로세스에 전체 권한을 부여하는 과정을 설명한다.",
  sections=[
    "프로세스 자격은 커널 구조체 안에 저장한다.",
    "커널 검사가 읽는 구조체에서 uid와 gid를 0으로 설정한다.",
    "루트 vnode를 실제 루트로 갱신해 감옥에서 빠져나온다.",
    "마운트나 디버그 동작을 막는 보안 플래그를 해제한다.",
    "디스크 파일이 아니라 검증자 함수에서 서명 검증을 비활성화한다.",
    "목표 달성에 필요한 최소 필드만 패치한다.",
    "가정 대신 syscall 호출로 권한 상승을 확인한다."],
  prereq=["ch04-01-kernel-basics.md"],
  gate=[
    "권한 상승에 쓰는 표준 커널 패치 네 가지를 말한다.",
    "각 패치가 해제하는 검사를 말한다.",
    "syscall 호출 하나로 권한 상승을 검증한다."])),

dict(file="ch04-03-payload.md", lab="labs/payload.html",
 en=dict(title="4.3 Payload delivery and persistence",
  purpose="This chapter explains how a payload enters the device and whether it stays.",
  sections=[
    "Run payloads in memory when possible. Disk writes increase risk.",
    "A loader maps and starts the payload after escalation.",
    "Persistence trades convenience against recovery, detection, and brick risk.",
    "A tethered chain runs again after every reboot.",
    "Common transports use a network socket, a USB drive, or a save file."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "Name three payload transports and one requirement for each.",
    "List three risks of persistent storage changes.",
    "State when to prefer in-memory execution over disk writes."]),
 ko=dict(title="4.3 페이로드 전달과 지속성",
  purpose="이 장은 페이로드를 기기에 전달하는 방법과 지속성 선택 기준을 설명한다.",
  sections=[
    "가능하면 페이로드를 메모리에서 실행한다. 디스크 쓰기는 위험을 높인다.",
    "로더는 권한 상승 뒤에 페이로드를 매핑하고 실행한다.",
    "지속성은 편의성과 맞바꿔 복구, 탐지, 벽돌 위험을 늘린다.",
    "테더드 체인은 매 재부팅마다 다시 실행한다.",
    "전송 경로로 네트워크 소켓, USB 드라이브, 세이브 파일을 주로 쓴다."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "페이로드 전송 경로 세 가지와 각각의 전제 조건을 말한다.",
    "영구 저장소 변경이 갖는 위험 세 가지를 나열한다.",
    "디스크 쓰기보다 메모리 실행을 선택해야 하는 기준을 말한다."])),

dict(file="ch04-04-post-exploitation.md", lab="labs/rollback.html",
 en=dict(title="4.4 Tools after exploitation",
  purpose="This chapter covers the tools that inspect and patch a live system safely.",
  sections=[
    "A debug server reads and writes target process memory on demand.",
    "Kernel logs and hooks expose runtime behavior.",
    "Verify original bytes before patching. Write code caves before jumps.",
    "Read back every patched byte and support clean rollback.",
    "Automate repeated steps, but keep recovery controls manual.",
    "Treat a silent tool as a broken tool and log every boundary."],
  prereq=["ch04-02-privilege-escalation.md", "ch04-03-payload.md"],
  gate=[
    "State why a patch writes code caves before jumps.",
    "Explain how to detect a stalled post-exploitation tool.",
    "Design a verified rollback sequence for one multi-line patch."]),
 ko=dict(title="4.4 탈옥 후의 도구",
  purpose="이 장은 실행 중인 시스템을 안전하게 검사하고 패치하는 도구를 다룬다.",
  sections=[
    "디버그 서버는 요청에 따라 대상 프로세스 메모리를 읽고 쓴다.",
    "커널 로그와 훅은 실행 시점 동작을 드러낸다.",
    "패치 전에 원본 바이트를 확인한다. 점프보다 코드 케이브를 먼저 쓴다.",
    "패치한 바이트를 모두 다시 읽고 깨끗이 롤백할 수 있게 만든다.",
    "반복 절차는 자동화하되 복구 제어는 수동으로 유지한다.",
    "응답 없는 도구는 고장 난 도구로 보고 모든 경계를 기록한다."],
  prereq=["ch04-02-privilege-escalation.md", "ch04-03-payload.md"],
  gate=[
    "점프보다 코드 케이브를 먼저 써야 하는 이유를 말한다.",
    "멈춘 사후 도구를 감지하는 방법을 설명한다.",
    "다중 줄 패치 하나에 대한 검증형 롤백 순서를 설계한다."])),

# --------------------------------------------------------------- part V -----
dict(file="ch05-01-lab.md", lab="labs/labsetup.html",
 en=dict(title="5.1 How to build a lab",
  purpose="This chapter sets up an isolated environment where failures stay safe.",
  sections=[
    "Use dedicated hardware that you can reset without data loss.",
    "Keep the lab device disconnected from personal accounts.",
    "An emulator teaches data structures. Real hardware proves runtime behavior.",
    "Save a clean snapshot before every experiment.",
    "Isolate the lab network and host test files locally.",
    "Capture logs and crash artifacts from the first run."],
  prereq=["ch00-03-scope-law-ethics.md"],
  gate=[
    "List three things that a lab device must never access.",
    "State one limit of an emulator.",
    "Write a reset procedure for one failed experiment."]),
 ko=dict(title="5.1 실험실을 만드는 법",
  purpose="이 장은 실패해도 안전한 격리 실험 환경을 구성한다.",
  sections=[
    "데이터 손실 없이 초기화할 수 있는 전용 하드웨어를 사용한다.",
    "실험 기기를 개인 계정에서 분리해 둔다.",
    "에뮬레이터는 자료 구조를 가르친다. 실제 하드웨어가 런타임 동작을 증명한다.",
    "모든 실험 전에 깨끗한 스냅숏을 저장한다.",
    "실험 네트워크를 격리하고 시험 파일을 로컬에서 호스팅한다.",
    "첫 실행부터 로그와 크래시 산출물을 수집한다."],
  prereq=["ch00-03-scope-law-ethics.md"],
  gate=[
    "실험 기기가 절대 접근하면 안 되는 대상 세 가지를 나열한다.",
    "에뮬레이터의 한계 하나를 말한다.",
    "실패한 실험 하나에 대한 초기화 절차를 작성한다."])),

dict(file="ch05-02-evidence.md", lab="labs/evidence.html",
 en=dict(title="5.2 Reproducibility and evidence",
  purpose="This chapter sets rules so another researcher can verify your findings.",
  sections=[
    "Store every offset with its target build, source, and verified flag.",
    "Log every run in three parts: action, observation, and conclusion.",
    "Separate an inconclusive run from a failed hypothesis.",
    "Keep a regression test for every confirmed bug.",
    "Archive raw logs before you write summaries."],
  prereq=["ch05-01-lab.md"],
  gate=[
    "Record one offset with its build, source, and verified status.",
    "Write one experiment log in the three-part format.",
    "Give one example of an inconclusive experiment and explain why."]),
 ko=dict(title="5.2 재현성과 증거",
  purpose="이 장은 다른 연구자가 결과를 검증할 수 있게 기록 규칙을 정한다.",
  sections=[
    "모든 오프셋에 대상 빌드, 출처, 검증 플래그를 함께 저장한다.",
    "모든 실행을 세 부분으로 기록한다. 수행, 관찰, 결론.",
    "판별 불가 실행과 가설 실패를 엄격히 분리한다.",
    "확인된 버그마다 회귀 테스트를 보관한다.",
    "요약을 쓰기 전에 원본 로그를 보존한다."],
  prereq=["ch05-01-lab.md"],
  gate=[
    "오프셋 하나를 빌드, 출처, 검증 상태와 함께 기록한다.",
    "세 부분 형식으로 실험 로그 하나를 작성한다.",
    "판별 불가 실험의 예 하나를 들고 이유를 설명한다."])),

dict(file="ch05-03-chain-integration.md", lab="labs/chain.html",
 en=dict(title="5.3 Chain integration",
  purpose="This chapter joins separate stages into one maintainable exploit chain.",
  sections=[
    "Define the exact interface between stages before you write code.",
    "Tag every error with the stage name to locate failures fast.",
    "Keep build-specific offsets in one configuration table.",
    "A tethered jailbreak lowers risk. A persistent jailbreak removes the boot step.",
    "Archive partial primitives because later bugs can reuse them."],
  prereq=["ch04-03-payload.md", "ch05-02-evidence.md"],
  gate=[
    "Write one interface specification between two chain stages.",
    "Identify the failing stage from one sample log line.",
    "Explain why one chain binds to one firmware build."]),
 ko=dict(title="5.3 체인 통합",
  purpose="이 장은 분리된 단계를 유지보수 가능한 하나의 익스플로잇 체인으로 통합한다.",
  sections=[
    "코드를 쓰기 전에 단계 사이의 정확한 인터페이스를 정의한다.",
    "실패 지점을 바로 찾도록 모든 오류에 단계 이름을 붙인다.",
    "빌드별 오프셋은 하나의 설정 표에 모아 둔다.",
    "테더드 탈옥은 위험을 낮춘다. 영구 탈옥은 부팅 단계를 없앤다.",
    "부분 프리미티브도 후속 버그에서 재사용하므로 보관한다."],
  prereq=["ch04-03-payload.md", "ch05-02-evidence.md"],
  gate=[
    "두 체인 단계 사이의 인터페이스 명세 하나를 작성한다.",
    "로그 한 줄에서 실패한 단계를 찾아낸다.",
    "체인 하나가 특정 펌웨어 빌드에 묶이는 이유를 설명한다."])),

# -------------------------------------------------------------- part VI -----
dict(file="ch06-01-bootloader.md",
 en=dict(title="6.1 Bootloaders and secure boot bypass",
  purpose="This chapter studies how boot-stage trust breaks in practice.",
  sections=[
    "Secure boot verifies each stage from ROM to the operating system.",
    "Most bypasses exploit an implementation mistake rather than weak math.",
    "Recovery modes are common targets because they run fewer checks.",
    "Rollback protection rejects images signed for older versions.",
    "When a vendor retires a key, every image under that key fails verification."],
  prereq=["ch00-02-trust-chain.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "Draw one secure boot chain and mark one weak check.",
    "Explain why recovery modes attract bootloader research.",
    "State what happens when a vendor retires a signing key."]),
 ko=dict(title="6.1 부트로더와 안전 부팅 우회",
  purpose="이 장은 부팅 단계의 신뢰가 실제로 깨지는 양상을 다룬다.",
  sections=[
    "안전 부팅은 ROM부터 운영체제까지 각 단계를 검증한다.",
    "대부분의 우회는 약한 암호가 아니라 구현 실수를 파고든다.",
    "복구 모드는 검사가 적어 흔한 연구 표적이 된다.",
    "롤백 방지는 구버전용으로 서명된 이미지를 거부한다.",
    "벤더가 키를 폐기하면 그 키로 서명된 모든 이미지가 검증에 실패한다."],
  prereq=["ch00-02-trust-chain.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "안전 부팅 사슬 하나를 그리고 약한 검사 지점을 표시한다.",
    "복구 모드가 부트로더 연구의 표적이 되는 이유를 설명한다.",
    "벤더가 서명 키를 폐기할 때 일어나는 결과를 말한다."])),

dict(file="ch06-02-browser.md", lab="labs/browser.html",
 en=dict(title="6.2 Browser engine exploitation",
  purpose="This chapter traces one browser chain from web input to the kernel.",
  sections=[
    "The renderer parses untrusted web content inside a sandboxed process.",
    "A JIT compiles bytecode to native code. Without a JIT, drop JIT bugs.",
    "The renderer sends privileged requests to a broker process.",
    "A full browser chain crosses renderer, broker, and kernel.",
    "Layered mitigations shrink the exploit window at each boundary.",
    "Public browser write-ups teach architecture, not only individual bugs."],
  prereq=["ch03-04-control-flow.md", "ch03-05-sandbox-escape.md", "ch04-01-kernel-basics.md"],
  gate=[
    "Draw the process boundaries for one web page load.",
    "Explain how a disabled JIT changes bug selection.",
    "Identify the broker process in one open-source browser."]),
 ko=dict(title="6.2 브라우저 엔진 익스플로잇",
  purpose="이 장은 웹 입력에서 커널까지 이어지는 브라우저 체인 하나를 추적한다.",
  sections=[
    "렌더러는 샌드박스 프로세스 안에서 신뢰할 수 없는 웹 콘텐츠를 파싱한다.",
    "JIT는 바이트코드를 네이티브 코드로 컴파일한다. JIT가 없으면 JIT 버그를 버린다.",
    "렌더러는 권한이 필요한 요청을 브로커 프로세스로 보낸다.",
    "전체 브라우저 체인은 렌더러, 브로커, 커널을 차례로 통과한다.",
    "중첩된 완화 기법은 각 경계에서 익스플로잇 창을 좁힌다.",
    "공개 브라우저 분석 글은 개별 버그뿐 아니라 구조를 가르친다."],
  prereq=["ch03-04-control-flow.md", "ch03-05-sandbox-escape.md", "ch04-01-kernel-basics.md"],
  gate=[
    "웹 페이지 로드 한 번에 걸치는 프로세스 경계를 그린다.",
    "JIT가 비활성일 때 버그 선별 기준이 어떻게 바뀌는지 설명한다.",
    "오픈소스 브라우저 하나에서 브로커 프로세스를 식별한다."])),

dict(file="ch06-03-kernel-uaf.md", lab="labs/race.html",
 en=dict(title="6.3 From kernel use-after-free to root",
  purpose="This chapter traces one kernel use-after-free from race to privilege escalation.",
  sections=[
    "A race lets two threads access the same kernel object.",
    "Thread scheduling or memory pressure widens the race window.",
    "Kernel heap shaping prepares adjacent slots around the free.",
    "A controlled allocation reclaims the freed kernel slot.",
    "The resulting primitive overwrites process credentials.",
    "Stabilize the sequence, handle retries, and save failure logs."],
  prereq=["ch03-01-heap.md", "ch03-02-uaf-alias.md", "ch04-01-kernel-basics.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "Draw one race window before and after widening.",
    "Name the freed object and the reclaiming object in one case study.",
    "State the recovery step when one race attempt misses."]),
 ko=dict(title="6.3 커널 use-after-free에서 루트까지",
  purpose="이 장은 커널 use-after-free 하나가 레이스에서 권한 상승까지 가는 길을 추적한다.",
  sections=[
    "레이스는 두 스레드가 같은 커널 객체에 접근하게 만든다.",
    "스레드 스케줄링이나 메모리 압박이 레이스 창을 넓힌다.",
    "커널 힙 셰이핑은 해제 지점 주변의 인접 슬롯을 준비한다.",
    "통제된 할당이 해제된 커널 슬롯을 재할당한다.",
    "확보한 프리미티브가 프로세스 자격을 덮어쓴다.",
    "절차를 안정화하고 재시도를 처리하며 실패 로그를 남긴다."],
  prereq=["ch03-01-heap.md", "ch03-02-uaf-alias.md", "ch04-01-kernel-basics.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "넓히기 전후의 레이스 창 하나를 그린다.",
    "사례 하나에서 해제 객체와 재할당 객체를 말한다.",
    "레이스 시도가 빗나갔을 때의 복구 절차를 말한다."])),
]

# Reference appendices (no artificial Gate or Before-you-read blocks)
APPENDICES = [
dict(file="appendix-b-toolchain.md",
 en=dict(title="B. Tools and environment",
  purpose="This reference lists the tools that the chapters use.",
  sections=[
    "Debuggers: gdb, lldb, and kernel debuggers.",
    "Disassemblers: Ghidra, IDA, and Binary Ninja.",
    "Fuzzers: AFL++, libFuzzer, and honggfuzz.",
    "Emulators: QEMU and Unicorn.",
    "Exploit libraries: pwntools and ROPgadget.",
    "Build tools: cross toolchains and buildroot."]),
 ko=dict(title="B. 도구와 환경",
  purpose="이 부록은 본문에서 사용하는 도구를 정리한다.",
  sections=[
    "디버거: gdb, lldb, 커널 디버거.",
    "디스어셈블러: Ghidra, IDA, Binary Ninja.",
    "퍼저: AFL++, libFuzzer, honggfuzz.",
    "에뮬레이터: QEMU, Unicorn.",
    "익스플로잇 라이브러리: pwntools, ROPgadget.",
    "빌드 도구: 크로스 툴체인, buildroot."])),

dict(file="appendix-c-reading.md",
 en=dict(title="C. Further reading",
  purpose="This reference lists the books, papers, and blogs behind this textbook.",
  sections=[
    "Books on operating system internals, compilers, and software security.",
    "Papers on heap shaping, JIT compilation, and control-flow integrity.",
    "Research blogs from Project Zero and independent security teams.",
    "Public regression test suites and fuzzing corpora.",
    "Open university courses and security conference talks."]),
 ko=dict(title="C. 더 읽을거리",
  purpose="이 부록은 이 교과서가 참고하는 책, 논문, 블로그를 안내한다.",
  sections=[
    "운영체제 내부, 컴파일러, 소프트웨어 보안 서적.",
    "힙 셰이핑, JIT 컴파일, 제어 흐름 무결성 논문.",
    "Project Zero와 독립 보안 연구팀의 분석 블로그.",
    "공개 회귀 테스트 모음과 퍼징 코퍼스.",
    "공개 대학 강의와 보안 컨퍼런스 발표."])),

dict(file="appendix-d-exercises.md",
 en=dict(title="D. Exercise index",
  purpose="This reference indexes the practical tasks across all chapters.",
  sections=[
    "Interactive labs run in the browser: labs/index.html.",
    "Lab 1.1 walks a page table. Lab 1.5 sets breakpoints and steps.",
    "Lab 3.1 frees a slot, reclaims it, and reads through a stale handle.",
    "Lab 4.2 changes credential fields and confirms with a syscall.",
    "Every chapter gate lists the practical tasks for that chapter.",
    "When prose completes, this appendix will tabulate chapter, task, and time."]),
 ko=dict(title="D. 실습 색인",
  purpose="이 부록은 모든 장의 실습 과제를 한곳에 색인한다.",
  sections=[
    "각 장의 검문소가 그 장의 실습 과제를 나열한다.",
    "본문 집필이 끝나면 이 부록에 장, 과제, 소요 시간 표를 채운다.",
    "본문이 완성되기 전에는 각 장의 검문소를 과제 목록으로 사용한다."])),

dict(file="appendix-e-record-template.md",
 en=dict(title="E. Evidence record template",
  purpose="This template turns an experiment into a checkable record.",
  sections=[
    "Offset record: name, offset, build, source, verified.",
    "Run record: action, observation, conclusion.",
    "Outcome: failed, inconclusive, or supported.",
    "Regression test: the build it fails on and the build it passes."]),
 ko=dict(title="E. 증거 기록 템플릿",
  purpose="이 템플릿은 실험을 검증 가능한 기록으로 바꾼다.",
  sections=[
    "오프셋 기록: 이름, 오프셋, 빌드, 출처, 검증.",
    "실행 기록: 수행, 관찰, 결론.",
    "결과: 실패, 판별 불가, 지지.",
    "회귀 테스트: 실패하는 빌드와 통과하는 빌드."])),
]

GLOSSARY_TITLE = {EN: "A. Glossary", KO: "A. 용어집"}

PARTS = [
 ("ch00-01-what-is-jailbreak.md",    "0 · Orientation",    "0 · 오리엔테이션"),
 ("ch01-01-privilege.md",            "I · Foundations",    "I · 기초"),
 ("ch02-01-vulnerability-classes.md","II · Finding bugs",  "II · 버그 찾기"),
 ("ch03-01-heap.md",                 "III · Reaching the kernel", "III · 커널로 가는 길"),
 ("ch04-01-kernel-basics.md",        "IV · The kernel",    "IV · 커널"),
 ("ch05-01-lab.md",                  "V · Practice",       "V · 실전"),
 ("ch06-01-bootloader.md",           "VI · Case studies",  "VI · 사례 연구"),
 ("appendix-a-glossary.md",          "Appendices",         "부록"),
]

# A chapter that declares a draft keeps its prose. The generator skips it,
# so writing a chapter never needs an edit to this file.
DRAFT_MARKERS = (
    "> Status: first draft.",
    "> 상태: 초안 1판.",
    # A template is finished content too. Without these, the generator
    # replaces a filled template with an outline stub on the next run.
    "> Status: template.",
    "> 상태: 템플릿.",
)


def is_written(path):
    if not os.path.exists(path):
        return False
    try:
        head = open(path, encoding="utf-8").read(400)
    except OSError:
        return False
    return any(m in head for m in DRAFT_MARKERS)

BYFILE = {c["file"]: c for c in CHAPTERS}
SIDEBAR_ORDER = (
    [c["file"] for c in CHAPTERS]
    + ["appendix-a-glossary.md"]
    + [a["file"] for a in APPENDICES]
)
ALL_TITLES = {
    **{c["file"]: {EN: c[EN]["title"], KO: c[KO]["title"]} for c in CHAPTERS},
    "appendix-a-glossary.md": GLOSSARY_TITLE,
    **{a["file"]: {EN: a[EN]["title"], KO: a[KO]["title"]} for a in APPENDICES},
}

HEAD = {EN: "Firmware Jailbreaking From Scratch", KO: "Firmware Jailbreaking From Scratch"}
HOME = {EN: "Introduction", KO: "들어가며"}
STYLE = {EN: "Style guide", KO: "집필 규칙"}

STATUS = {
 EN: "> Status: outline. No prose yet.",
 KO: "> 상태: 개요. 본문은 아직 없다.",
}
LABEL = {
 EN: dict(purpose="## Purpose", covers="## What this chapter covers",
          ref_contents="## Contents",
          before="## Before you read",
          before_note="Read these chapters first:",
          gate="## Gate", gate_note="Complete this chapter when you can:",
          lab="## Lab"),
 KO: dict(purpose="## 목적", covers="## 이 장에서 다루는 것",
          ref_contents="## 구성",
          before="## 먼저 읽을 것",
          before_note="다음 장을 먼저 읽는다:",
          gate="## 검문소", gate_note="다음을 수행할 수 있으면 이 장을 통과한다:",
          lab="## 실습"),
}

# --------------------------------------------------------------- glossary ---
# Complete term table covering every recurring technical term in the outlines.
TERMS = [
 ("address space", "the range of virtual addresses that one process can use", "한 프로세스가 사용할 수 있는 가상 주소 범위"),
 ("alias", "two references that point to the same memory slot", "같은 메모리 슬롯을 가리키는 두 참조"),
 ("ASLR", "random placement of memory regions at load time", "로드 시점에 메모리 영역을 무작위로 배치하는 방어"),
 ("bootloader", "early code that verifies and loads the operating system", "운영체제를 검증하고 로드하는 초기 코드"),
 ("broker", "a higher-privilege process that validates requests from a sandbox", "샌드박스의 요청을 검증하는 상위 권한 프로세스"),
 ("capability", "a fine-grained permission bit attached to a process", "프로세스에 부여하는 세분화된 권한 비트"),
 ("CET", "hardware shadow stack and indirect-branch tracking", "하드웨어 섀도 스택과 간접 분기 추적 기능"),
 ("CFI", "checks that restrict indirect calls to valid target functions", "간접 호출을 허용된 대상 함수로 제한하는 검사"),
 ("chroot", "an operation that changes the apparent root directory of a process", "프로세스가 보는 루트 디렉터리를 바꾸는 동작"),
 ("credential", "the kernel record that defines the identity and rights of a process", "프로세스의 신원과 권한을 정의하는 커널 기록"),
 ("dangling reference", "a pointer or handle that still refers to freed memory", "이미 해제된 메모리를 계속 가리키는 포인터나 핸들"),
 ("denormal", "a floating-point value near zero that often reveals raw pointer bits", "0에 가까운 부동소수점 값으로 원시 포인터 비트를 드러내는 형태"),
 ("direct map", "a kernel window that maps physical memory at a fixed offset", "물리 메모리를 고정 오프셋에 매핑하는 커널 창"),
 ("double free", "two free calls on the same memory allocation", "같은 메모리 할당에 대한 두 번의 해제 호출"),
 ("ELF", "the standard executable and linkable binary format on Unix systems", "유닉스 계열의 표준 실행 및 링크 바이너리 형식"),
 ("fuzzer", "a tool that mutates inputs automatically to find bugs", "버그를 찾기 위해 입력을 자동 변형하는 도구"),
 ("gadget", "a short instruction sequence that ends in a return or jump", "return이나 분기로 끝나는 짧은 명령열"),
 ("gid", "the numeric group identifier of a process", "프로세스의 숫자 그룹 식별자"),
 ("harness", "small driver code that feeds fuzzer inputs to a target function", "퍼저 입력을 대상 함수에 전달하는 소형 드라이버 코드"),
 ("hypervisor", "a privileged layer below the kernel that isolates operating systems", "커널 아래에서 운영체제를 격리하는 특권 계층"),
 ("ioctl", "a system call that sends device-specific commands to a driver", "드라이버에 장치 전용 명령을 보내는 시스템 콜"),
 ("IPC", "inter-process communication between separate address spaces", "서로 다른 주소 공간 사이의 프로세스 간 통신"),
 ("jail", "a kernel structure that restricts the system view of a process", "프로세스의 시스템 시야를 제한하는 커널 구조체"),
 ("jailbreak", "the removal of restrictions that stop unsigned code from running", "서명되지 않은 코드 실행을 막는 제한을 제거하는 일"),
 ("JOP", "execution by chaining instruction sequences that end in indirect jumps", "간접 분기로 끝나는 명령열을 연결하는 실행 기법"),
 ("KASLR", "ASLR applied to kernel memory at boot time", "부팅 시 커널 메모리에 적용하는 ASLR"),
 ("kernel space", "the privileged memory region that runs kernel code", "커널 코드가 실행되는 특권 메모리 영역"),
 ("kread/kwrite", "primitives that read or write arbitrary kernel memory", "임의의 커널 메모리를 읽거나 쓰는 프리미티브"),
 ("leak", "a disclosure of a secret address or value from the target", "대상에서 비밀 주소나 값을 알아내는 일"),
 ("loader", "a component that maps a binary or payload and starts execution", "바이너리나 페이로드를 매핑하고 실행을 시작하는 구성 요소"),
 ("Mach-O", "the native executable binary format on Apple operating systems", "애플 운영체제의 네이티브 실행 바이너리 형식"),
 ("MMU", "the hardware unit that translates virtual addresses to physical addresses", "가상 주소를 물리 주소로 번역하는 하드웨어 장치"),
 ("out-of-bounds", "a read or write outside the allocated bounds of an object", "객체의 할당 경계 밖을 읽거나 쓰는 접근"),
 ("PAC", "a cryptographic tag that authenticates a pointer value", "포인터 값을 인증하는 암호화 태그"),
 ("page table", "the tree structure that maps virtual pages to physical frames", "가상 페이지를 물리 프레임에 매핑하는 트리 구조"),
 ("page walk", "the traversal of page table levels from root to leaf", "페이지 테이블을 루트에서 리프까지 순회하는 과정"),
 ("panic", "an unrecoverable kernel error that halts the device", "기기를 즉시 중단시키는 복구 불가능한 커널 오류"),
 ("payload", "code that executes after an exploit succeeds", "익스플로잇 성공 뒤에 실행하는 코드"),
 ("PE", "the native executable binary format on Windows", "윈도우의 네이티브 실행 바이너리 형식"),
 ("persistent", "a jailbreak that survives a reboot without external help", "외부 도움 없이 재부팅 후에도 유지되는 탈옥"),
 ("physical address", "an actual byte location in RAM", "RAM 내부의 실제 바이트 위치"),
 ("primitive", "a reusable exploit capability such as leak, read, write, or control", "유출, 읽기, 쓰기, 제어 같은 재사용 가능한 익스플로잇 능력"),
 ("race", "a bug where concurrent threads change state between check and use", "동시 스레드가 검사와 사용 사이에 상태를 바꾸는 버그"),
 ("reclaim", "the reuse of a freed heap slot by a controlled allocation", "통제된 할당으로 해제된 힙 슬롯을 다시 차지하는 일"),
 ("rollback protection", "a check that rejects older signed firmware images", "구버전 서명 펌웨어 이미지를 거부하는 검사"),
 ("ROM", "immutable read-only memory that holds the first boot code", "최초 부팅 코드를 담는 변경 불가능한 읽기 전용 메모리"),
 ("ROP", "execution by chaining instruction sequences that end in return", "return으로 끝나는 명령열을 연결하는 실행 기법"),
 ("sandbox", "a policy profile that limits the resources a process can access", "프로세스가 접근할 수 있는 자원을 제한하는 정책 프로필"),
 ("shaping", "the deliberate arrangement of heap objects before a trigger", "트리거 전에 힙 객체를 의도적으로 배치하는 작업"),
 ("SMAP", "hardware enforcement that blocks kernel data access to user pages", "커널이 유저 페이지 데이터에 접근하지 못하게 막는 하드웨어 방어"),
 ("SMEP", "hardware enforcement that blocks kernel execution of user pages", "커널이 유저 페이지 코드를 실행하지 못하게 막는 하드웨어 방어"),
 ("spray", "repeated allocation of objects to fill free slots in one size class", "한 크기 클래스의 빈 슬롯을 채우기 위한 반복 할당"),
 ("stack canary", "a secret value on the stack that detects buffer overwrites", "버퍼 덮어쓰기를 감지하기 위해 스택에 두는 비밀 값"),
 ("syscall", "the controlled entry point from user space into kernel space", "유저 공간에서 커널 공간으로 들어가는 통제된 진입점"),
 ("tethered", "a jailbreak that requires a computer to re-run after each reboot", "재부팅마다 컴퓨터로 다시 실행해야 하는 탈옥"),
 ("type confusion", "a bug that interprets memory of one type as another type", "한 타입의 메모리를 다른 타입으로 해석하는 버그"),
 ("uid", "the numeric user identifier of a process", "프로세스의 숫자 사용자 식별자"),
 ("use-after-free", "access to memory after the allocator releases it", "할당자가 해제한 메모리에 다시 접근하는 버그"),
 ("user space", "the unprivileged memory region that runs normal applications", "일반 응용 프로그램이 실행되는 비특권 메모리 영역"),
 ("virtual address", "an address that a process uses before MMU translation", "MMU 번역 전에 프로세스가 사용하는 주소"),
 ("vnode", "the kernel representation of an open file or directory", "열린 파일이나 디렉터리를 나타내는 커널 객체"),
 ("W^X", "a memory policy that forbids writable and executable permissions together", "쓰기 권한과 실행 권한을 동시에 금지하는 메모리 정책"),
 ("copy-on-write", "a mapping where a write creates a private copy for one process", "쓰기가 한 프로세스의 사적 복사본을 만드는 매핑"),
 ("code cave", "free bytes in a code page where a patch places new instructions", "패치가 새 명령을 두는 코드 페이지의 빈 바이트"),
 ("watchpoint", "a debug trigger that stops on a read or a write to an address", "한 주소의 읽기나 쓰기에서 멈추는 디버그 트리거"),
 ("rollback", "restoring the original bytes of a patch", "패치의 원본 바이트를 복원하는 일"),
 ("restore", "putting a value back to what it was", "값을 원래대로 되돌리는 일"),
 ("offset table", "the record of offsets, with build and source", "빌드와 출처를 함께 기록한 오프셋 표"),
 ("jailbreak chain", "the ordered stages that turn a bug into owner code", "버그를 소유자 코드로 바꾸는 순서 있는 단계"),
]

# ---------------------------------------------------------- writing rules ---
RULES_EN = [
 ("Write short sentences.",
  "Keep one fact per sentence. Stay under 20 words.",
  "The allocator frees the object when the last reference ends, and a dangling reference still points at the freed slot.",
  "The reference count reaches zero. The allocator frees the object. A dangling reference still points to the slot."),
 ("Use active voice.",
  "Name the actor that performs the action.",
  "The page table is read by the page walk.",
  "The page walk reads the page table."),
 ("Use present tense for behavior and imperative for steps.",
  "State facts in present tense. Write instructions as direct commands.",
  "The offset would then be added by the reader.",
  "Add the offset. Read the field."),
 ("Use one word for one meaning.",
  "Follow the glossary. Do not substitute synonyms or metaphors.",
  "A mistake can kill the console during the fight in kernel space.",
  "A bad write can panic the device in kernel space."),
 ("Use American English spelling.",
  "Write defense, optimization, uninitialized, randomize, stabilize, and behavior.",
  "Compiler optimisation randomises the layout.",
  "Compiler optimization randomizes the layout."),
 ("Write verifiable steps.",
  "Every instruction ends in a checkable result.",
  "Familiarize yourself with the allocator.",
  "Allocate two objects. Free the first. Check whether the next allocation reuses the slot."),
 ("Keep symbols out of prose.",
  "Use words in prose. Keep arrows and math symbols inside code blocks.",
  "leak → read → write → control",
  "The ladder runs leak, read, write, and control."),
 ("Put the topic first.",
  "Start each sentence with its subject.",
  "After the boot chain completes, the kernel starts.",
  "The boot chain completes. The kernel starts."),
 ("Keep paragraphs short.",
  "Limit each paragraph to five sentences.",
  None, None),
 ("State what is missing.",
  "Mark outlines as outlines. Mark open questions as open.",
  None, None),
]

RULES_KO = [
 ("짧은 문장을 쓴다.",
  "한 문장에 사실 하나만 담는다. 20단어 이내를 유지한다.",
  "마지막 참조가 끝나면 할당자가 객체를 해제하고, 댕글링 참조는 해제된 슬롯을 계속 가리키게 된다.",
  "참조 카운트가 0에 도달한다. 할당자가 객체를 해제한다. 댕글링 참조는 그 슬롯을 계속 가리킨다."),
 ("능동태를 쓴다.",
  "행동의 주체를 명시한다.",
  "페이지 테이블은 페이지 워크에 의해 읽힌다.",
  "페이지 워크가 페이지 테이블을 읽는다."),
 ("설명은 현재형으로, 절차는 간결한 평서형으로 쓴다.",
  "본문과 검문소의 문체를 평서형(~한다)으로 통일한다.",
  "이 장은 과정을 설명합니다. 다음 단계를 수행한다.",
  "이 장은 과정을 설명한다. 다음 단계를 수행한다."),
 ("한 단어에 하나의 뜻만 둔다.",
  "용어집의 단어를 그대로 쓴다. 동의어나 은유로 바꾸지 않는다.",
  "실수 한 번이 커널 싸움에서 콘솔을 죽일 수 있다.",
  "잘못된 쓰기가 커널 공간에서 기기에 패닉을 일으킨다."),
 ("미국식 영문 표기를 따른다.",
  "영문 용어는 defense, optimization, uninitialized, behavior 기준을 따른다.",
  "Compiler optimisation randomises the layout.",
  "Compiler optimization randomizes the layout."),
 ("검증 가능한 절차를 쓴다.",
  "모든 단계는 확인할 수 있는 결과로 끝낸다.",
  "할당자의 동작을 충분히 이해한다.",
  "객체 두 개를 할당한다. 첫째를 해제한다. 다음 할당이 같은 슬롯을 재사용하는지 확인한다."),
 ("본문 문장에 기호를 쓰지 않는다.",
  "문장에서는 말을 쓴다. 화살표와 수식 기호는 코드 블록 안에만 둔다.",
  "유출 → 읽기 → 쓰기 → 제어",
  "사다리는 유출, 읽기, 쓰기, 제어 순서다."),
 ("주제를 문장 앞에 둔다.",
  "설명하려는 대상으로 문장을 시작한다.",
  "부팅 사슬이 끝난 뒤에 커널이 시작된다.",
  "부팅 사슬이 끝난다. 커널이 시작된다."),
 ("단락을 짧게 유지한다.",
  "한 단락은 다섯 문장 이하로 제한한다.",
  None, None),
 ("빠진 내용을 숨기지 않는다.",
  "개요는 개요로 표시한다. 열린 질문은 열린 상태로 명시한다.",
  None, None),
]

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Firmware Jailbreaking From Scratch</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/docsify@4.13.1/lib/themes/vue.css">
<style>
  :root {{ --theme-color: #2c6a44; }}
  .sidebar {{ font-size: 14px; }}
  .sidebar .part {{ color: #8899aa; font-size: 11px; letter-spacing: .08em;
                    text-transform: uppercase; display: block;
                    margin: 24px 0 8px; padding: 0 15px; }}
  .sidebar .lang {{ display: flex; gap: 8px; margin: 0 0 18px; padding-left: 17px;
                    font-size: 12px; }}
  .sidebar .lang a {{ padding: 2px 8px; border-radius: 4px; border: 1px solid #d8dde3;
                      text-decoration: none; color: #56606b; }}
  .sidebar .lang a.on {{ background: #2c6a44; border-color: #2c6a44; color: #fff; }}
  .markdown-section {{ max-width: 860px; }}
  .markdown-section table {{ display: table; width: 100%; }}
  .markdown-section .note {{ border-left: 3px solid #2c6a44; padding: 8px 14px;
                             background: #f7f9f7; color: #33413a; }}
</style>
</head>
<body>
<div id="app"></div>
<script>
/* One docsify instance per language directory. basePath is this directory,
   so a sidebar link "ch01-01-privilege.md" resolves to this tree only. */
(function () {{
  var HERE = '{lang}';

  window.$docsify = {{
    name: 'Firmware Jailbreaking From Scratch',
    repo: 'Curt-Park/firmware-jailbreak-from-scratch',
    externalLinkTarget: '_self',
    externalLinkRel: '',
    loadSidebar: '_sidebar.md',
    subMaxLevel: 2,
    maxLevel: 3,
    auto2top: true,
    search: {{
      placeholder: '{search}',
      noData: '{nodata}',
      depth: 3
    }},
    pagination: {{ crossChapter: true }},
    copyCode: {{ buttonText: '{copy}' }},
    plugins: [
      function (hook) {{
        hook.doneEach(function () {{
          /* both trees use identical filenames, so the hash IS the page name */
          var hash = location.hash || '#/README.md';
          var en = document.getElementById('lang-en');
          var ko = document.getElementById('lang-ko');
          if (en) {{ en.href = '../en/' + hash; en.className = HERE === 'en' ? 'on' : ''; }}
          if (ko) {{ ko.href = '../ko/' + hash; ko.className = HERE === 'ko' ? 'on' : ''; }}
          try {{ localStorage.setItem('jfs-lang', HERE); }} catch (e) {{}}
        }});
      }}
    ]
  }};
}})();
</script>
<script src="https://cdn.jsdelivr.net/npm/docsify@4.13.1/lib/docsify.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/docsify@4.13.1/lib/plugins/search.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/docsify@4.13.1/lib/plugins/pagination.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/docsify@4.13.1/lib/plugins/copy-code.min.js"></script>
</body>
</html>
"""

ROOT_INDEX = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Firmware Jailbreaking From Scratch</title>
<script>
/* Pick a language, then hand over to that tree's own docsify instance. */
(function () {{
  var LANGS = ['en', 'ko'], DEFAULT_LANG = 'en';
  var m = location.search.match(/[?&]lang=(en|ko)\b/);
  var lang = (m && m[1]) || (function () {{
    try {{ return localStorage.getItem('jfs-lang'); }} catch (e) {{ return null; }}
  }})() || DEFAULT_LANG;
  if (LANGS.indexOf(lang) < 0) lang = DEFAULT_LANG;
  location.replace(lang + '/' + (location.hash || ''));
}})();
</script>
</head>
<body>
<p>Redirecting to <a href="en/">the English edition</a>.</p>
</body>
</html>
"""

# ----------------------------------------------------------------- output ---
def render_prereq(ch, lang):
    out = []
    for f in ch[lang]["prereq"]:
        out.append("- [%s](%s)" % (BYFILE[f][lang]["title"], f))
    return out

def chapter_stub(ch, lang):
    d = ch[lang]
    L = LABEL[lang]
    lines = [
        "# %s" % d["title"], "",
        STATUS[lang], "",
        L["purpose"], "",
        d["purpose"], "",
        L["covers"], "",
        *("- " + s for s in d["sections"]), "",
    ]
    if ch.get("lab"):
        lines += [L["lab"], "",
                  {EN: "Run this chapter's lab in the browser: [%s](%s ':ignore')",
                   KO: "이 장의 실습을 브라우저에서 실행한다: [%s](%s ':ignore')"}[lang]
                  % ({EN: "open the lab", KO: "실습 열기"}[lang], "../" + ch["lab"]), ""]
    lines += [
        L["before"], "",
    ]
    if d["prereq"]:
        lines.append(L["before_note"])
        lines.append("")
        lines.extend(render_prereq(ch, lang))
    else:
        lines.append({EN: "None. Start here.", KO: "없다. 이 장에서 시작한다."}[lang])
    lines.extend([
        "",
        L["gate"], "",
        L["gate_note"], "",
        *("- " + g for g in d["gate"]), "",
    ])
    return "\n".join(lines)

def appendix_stub(app, lang):
    d = app[lang]
    L = LABEL[lang]
    lines = [
        "# %s" % d["title"], "",
        STATUS[lang], "",
        L["purpose"], "",
        d["purpose"], "",
        L["ref_contents"], "",
        *("- " + s for s in d["sections"]), "",
    ]
    return "\n".join(lines)

def exercise_index(lang):
    """Generated from the chapter table so the index cannot drift from the book."""
    table = [
        ("1.1 Page walk", "1.1 페이지 워크", "address.html", "1.1",
         "Four-level walk, then two routes to one frame",
         "4단계 워크, 그리고 한 프레임으로 가는 두 경로"),
        ("1.2 Process and jail", "1.2 프로세스와 감옥", "process.html", "1.2",
         "Change credentials and the jail root, then check both",
         "자격과 감옥 루트를 바꾸고 둘 다 확인한다"),
        ("1.3 Offset to address", "1.3 오프셋에서 주소로", "rva.html", "1.3",
         "Base plus RVA, then change the base",
         "베이스 더하기 RVA, 그리고 베이스 변경"),
        ("1.4 Read a function", "1.4 함수 읽기", "assembly.html", "1.4",
         "Trace both branches and name the deciding instruction",
         "두 분기를 추적하고 결정 명령을 말한다"),
        ("1.5 Breakpoints", "1.5 브레이크포인트", "debugger.html", "1.5",
         "Stop before an instruction, step, compare registers",
         "명령 앞에서 멈추고, 스텝하고, 레지스터 비교"),
        ("2.2 Rank the surface", "2.2 표면 순위", "surface.html", "2.2",
         "Sort by privilege and reachability",
         "권한과 도달성으로 정렬한다"),
        ("2.3 Coverage fuzzing", "2.3 커버리지 퍼징", "fuzzing.html", "2.3",
         "Watch the corpus grow as paths are found",
         "경로가 발견되며 코퍼스가 커지는 과정"),
        ("2.4 Classify a crash", "2.4 크래시 분류", "crash.html", "2.4",
         "Read, write, and execute faults compared",
         "읽기, 쓰기, 실행 오류를 비교한다"),
        ("2.5 Debug ports", "2.5 디버그 포트", "hardware.html", "2.5",
         "Capture a boot log and dump the flash",
         "부트 로그를 캡처하고 플래시를 덤프한다"),
        ("3.1 Heap reuse", "3.1 힙 재사용", "heap.html", "3.1, 3.2",
         "Free a slot, reclaim it, read through the stale handle",
         "슬롯 해제, 재할당, 낡은 핸들로 읽기"),
        ("3.3 Finding a pointer", "3.3 포인터 찾기", "leak.html", "3.3",
         "Scan for denormals and recognise raw addresses",
         "denormal을 찾아 원시 주소를 알아낸다"),
        ("3.4 ROP chain", "3.4 ROP 체인", "rop.html", "3.4",
         "Chain three gadgets into one memory write",
         "가젯 세 개를 하나의 메모리 쓰기로 엮는다"),
        ("4.1 Kernel offsets", "4.1 커널 오프셋", "offsets.html", "4.1",
         "Find offsets, then verify each one",
         "오프셋을 찾고 각각을 검증한다"),
        ("4.2 Escalation", "4.2 권한 상승", "credentials.html", "4.2",
         "Change three fields, confirm with a syscall",
         "필드 세 개 변경, syscall로 확인"),
        ("4.3 Payload delivery", "4.3 페이로드 전달", "payload.html", "4.3",
         "Four checks in order before the payload matters",
         "네 검사를 순서대로 통과한다"),
        ("4.4 Patch and rollback", "4.4 패치와 롤백", "rollback.html", "4.4",
         "Cave before jump, restore in reverse",
         "점프보다 케이브, 역순으로 복원"),
        ("5.1 Lab readiness", "5.1 실험실 준비", "labsetup.html", "5.1",
         "Restore, reboot, dump before a destructive step",
         "복원, 재부팅, 덤프를 파괴 단계 전에 확인한다"),
        ("5.2 Record an offset", "5.2 오프셋 기록", "evidence.html", "5.2",
         "Five columns make an offset a measurement",
         "다섯 열이 오프셋을 측정으로 만든다"),
        ("5.3 Chain integration", "5.3 체인 통합", "chain.html", "5.3",
         "Find the failing stage from a tagged log",
         "태그 로그로 실패 단계를 찾는다"),
        ("6.2 Process boundaries", "6.2 프로세스 경계", "browser.html", "6.2",
         "Renderer, broker, kernel, and what each hop needs",
         "렌더러, 브로커, 커널과 각 단계의 조건"),
        ("6.3 Race window", "6.3 레이스 창", "race.html", "6.3",
         "Widen the gap between check and use",
         "검사와 사용 사이의 틈을 넓힌다"),
    ]

    if lang == EN:
        lines = ["# %s" % APPENDICES[2][lang]["title"], "",
                 "> Status: generated from the chapter table.", "",
                 "## Purpose", "",
                 "This index lists every practical task in the book.", "",
                 "## Labs", "",
                 "| Lab | Chapter | What it demonstrates |", "|---|---|---|"]
        for en, ko, f, ch, desc, kdesc in table:
            lines.append("| [%s](../labs/%s ':ignore') | %s | %s |" % (en, f, ch, desc))
        lines += ["", "## Gates by chapter", "",
                  "| Chapter | Lab | Gate items |", "|---|---|---|"]
        for c in CHAPTERS:
            lab = "yes" if c.get("lab") else ""
            lines.append("| [%s](%s) | %s | %d |" % (c[lang]["title"], c["file"], lab, len(c[lang]["gate"])))
        lines += ["", "Each gate lists the tasks that the chapter expects. Open the chapter to read them.", ""]
    else:
        lines = ["# %s" % APPENDICES[2][lang]["title"], "",
                 "> 상태: 장 표에서 생성됨.", "",
                 "## 목적", "",
                 "이 색인은 책의 모든 실습 과제를 나열한다.", "",
                 "## 실습", "",
                 "| 실습 | 장 | 보여주는 것 |", "|---|---|---|"]
        for en, ko, f, ch, desc, kdesc in table:
            lines.append("| [%s](../labs/%s ':ignore') | %s | %s |" % (ko, f, ch, kdesc))
        lines += ["", "## 장별 검문소", "",
                  "| 장 | 실습 | 검문 항목 |", "|---|---|---|"]
        for c in CHAPTERS:
            lab = "있음" if c.get("lab") else ""
            lines.append("| [%s](%s) | %s | %d |" % (c[lang]["title"], c["file"], lab, len(c[lang]["gate"])))
        lines += ["", "각 검문소가 그 장이 요구하는 과제를 나열한다. 장을 열어 읽는다.", ""]

    return "\n".join(lines)


def sidebar(lang):
    out = [
        '<div class="lang"><a id="lang-en" href="../en/">English</a>'
        '<a id="lang-ko" href="../ko/">한국어</a></div>', "",
        "- [%s](README.md)" % HOME[lang],
        "- [%s](WRITING.md)" % STYLE[lang],
        "- [%s](../labs/index.html ':ignore')" % {EN: "Labs", KO: "실습"}[lang],
    ]
    for f in SIDEBAR_ORDER:
        for pf, en_part, ko_part in PARTS:
            if pf == f:
                out.append("")
                out.append('<span class="part">%s</span>' % (en_part if lang == EN else ko_part))
                out.append("")
                break
        out.append("- [%s](%s)" % (ALL_TITLES[f][lang], f))
    out.append("")
    return "\n".join(out)

def glossary(lang):
    lines = [
        "# %s" % GLOSSARY_TITLE[lang], "",
        {EN: "One term, one meaning. This table fixes the terms that this book uses.",
         KO: "한 용어에 하나의 뜻만 둔다. 이 표가 이 책의 용어를 고정한다."}[lang], "",
    ]
    if lang == EN:
        lines.extend(["| Term | Meaning |", "|---|---|"])
        for term, en_def, _ in TERMS:
            lines.append("| **%s** | %s |" % (term, en_def))
        lines.extend(["", "Vendor code can use different names. For example, `prison` in code maps to `jail` here.", ""])
    else:
        lines.extend(["| 용어 | 뜻 |", "|---|---|"])
        for term, _, ko_def in TERMS:
            lines.append("| **%s** | %s |" % (term, ko_def))
        lines.extend(["", "벤더 코드는 다른 이름을 쓸 수 있다. 예를 들어 코드의 `prison`은 이 책의 `jail`(감옥)에 해당한다.", ""])
    return "\n".join(lines)

def writing(lang):
    rules = RULES_EN if lang == EN else RULES_KO
    lines = [
        "# %s" % STYLE[lang], "",
        {EN: "This book uses a controlled technical style based on ASD-STE100. These rules keep every chapter short, direct, and consistent.",
         KO: "이 책은 ASD-STE100에 기반한 통제 문체를 사용한다. 아래 규칙으로 모든 장을 짧고 명료하며 일관되게 유지한다."}[lang], "",
    ]
    for i, (head, desc, bad, good) in enumerate(rules, 1):
        lines.extend(["## %d. %s" % (i, head), "", desc, ""])
        if bad:
            lines.extend([
                {EN: "Bad:", KO: "나쁨:"}[lang], "", "> %s" % bad, "",
                {EN: "Good:", KO: "좋음:"}[lang], "", "> %s" % good, "",
            ])
    if lang == EN:
        lines.extend([
            "## Chapter template", "",
            "Every chapter follows one structure:", "",
            "1. **Status**: outline, draft, or complete.",
            "2. **Purpose**: one sentence stating the goal.",
            "3. **Before you read**: clickable links to prerequisite chapters.",
            "4. **Concepts**: short sections with diagrams and code.",
            "5. **Exercise**: reproducible steps on a lab device.",
            "6. **Gate**: verifiable checklist items.", "",
            "The [glossary](appendix-a-glossary.md) fixes every technical term. Update the glossary before you introduce a new term.", "",
        ])
    else:
        lines.extend([
            "## 장 템플릿", "",
            "모든 장은 하나의 구조를 따른다:", "",
            "1. **상태**: 개요, 초안, 완료 중 하나를 적는다.",
            "2. **목적**: 목표를 한 문장으로 적는다.",
            "3. **먼저 읽을 것**: 선수 장으로 연결되는 링크를 적는다.",
            "4. **개념**: 그림과 코드를 포함한 짧은 절로 설명한다.",
            "5. **실습**: 실험 기기에서 재현할 수 있는 단계를 적는다.",
            "6. **검문소**: 검증 가능한 체크리스트를 적는다.", "",
            "[용어집](appendix-a-glossary.md)이 모든 기술 용어를 고정한다. 새 용어를 쓰기 전에 용어집을 먼저 갱신한다.", "",
        ])
    return "\n".join(lines)

# ------------------------------------------------------------------ linter --
def lint():
    errors = []

    # 1. Sidebar completeness & broken links
    for lang in (EN, KO):
        sb_path = os.path.join(lang, "_sidebar.md")
        sb = open(sb_path, encoding="utf-8").read()
        sb_links = re.findall(r'\]\(([^)\s]+\.md)[^)]*\)', sb)
        files = sorted(f for f in os.listdir(lang) if f.endswith(".md") and f != "_sidebar.md")
        for f in files:
            if f not in sb_links:
                errors.append(f"sidebar missing: {lang}/{f}")
        for l in sb_links:
            if not os.path.exists(os.path.join(lang, l)):
                errors.append(f"sidebar broken link: {lang}/{l}")
        part_hdr = "Appendices" if lang == EN else "부록"
        if part_hdr not in sb:
            errors.append(f"sidebar missing part header: {lang} ({part_hdr})")

        # Internal links in all md files
        for f in files:
            path = os.path.join(lang, f)
            txt = open(path, encoding="utf-8").read()
            for m in re.findall(r'\]\(([^)#:]+\.md)\)', txt):
                target = os.path.normpath(os.path.join(lang, m))
                if not os.path.exists(target):
                    errors.append(f"broken link in {path}: {m}")

    # 2. Symbols in prose (ignore code blocks & WRITING.md Bad: examples)
    sym_re = re.compile(r'[→×≠—–…]')
    for lang in (EN, KO):
        for f in sorted(glob.glob(f"{lang}/*.md")):
            if f.endswith("_sidebar.md"):
                continue
            in_code = False
            for lineno, line in enumerate(open(f, encoding="utf-8"), 1):
                if line.strip().startswith("```"):
                    in_code = not in_code
                    continue
                if in_code:
                    continue
                if f.endswith("WRITING.md") and line.strip().startswith(">"):
                    continue
                if sym_re.search(line):
                    errors.append(f"banned symbol in {f}:{lineno}: {line.strip()}")

    # 3. English STE checks: sentence length <= 20, no passive, no UK spelling, no vendor leftovers
    passive_re = re.compile(
        r'\b(is|are|was|were|be|been|being)\s+\w+(ed|en|written|built|done|made|known|shown|seen|read|found|kept|run|set|held|told)\b',
        re.I,
    )
    uk_re = re.compile(r'\b(defence|defences|optimisation|uninitialised|randomises|stabilise|behaviour|favourite)\b', re.I)
    vendor_re = re.compile(r'\b(console|ps5|playstation|sony)\b', re.I)
    for f in sorted(glob.glob("en/*.md")):
        if f.endswith("_sidebar.md"):
            continue
        in_code = False
        for lineno, line in enumerate(open(f, encoding="utf-8"), 1):
            if line.strip().startswith("```"):
                in_code = not in_code
                continue
            if in_code or line.startswith("|"):
                continue
            if line.startswith("#"):
                if uk_re.search(line):
                    errors.append(f"UK spelling in heading {f}:{lineno}: {line.strip()}")
                if vendor_re.search(line):
                    errors.append(f"vendor term in heading {f}:{lineno}: {line.strip()}")
                continue
            if f.endswith("WRITING.md") and line.strip().startswith(">"):
                continue
            for s in re.split(r'(?<=[.!?])\s+', line.strip()):
                words = re.findall(r"[A-Za-z0-9'^_-]+", s)
                if len(words) > 20:
                    errors.append(f"long sentence ({len(words)}w) in {f}:{lineno}: {s}")
            m = passive_re.search(line)
            if m and not f.endswith("WRITING.md"):
                # Allow adjectival "signed", "isolated", "shared", "trusted", "dedicated", "untrusted", "sandboxed", "controlled", "fixed", "expected"
                participle = m.group(0).split()[-1].lower()
                if participle not in ("signed", "isolated", "shared", "trusted", "dedicated", "untrusted", "sandboxed", "controlled", "fixed", "expected", "related", "disconnected", "based"):
                    errors.append(f"passive voice in {f}:{lineno}: {m.group(0)} | {line.strip()}")
            if uk_re.search(line) and not f.endswith("WRITING.md"):
                errors.append(f"UK spelling in {f}:{lineno}: {line.strip()}")
            if vendor_re.search(line):
                errors.append(f"vendor term in {f}:{lineno}: {line.strip()}")

    # 4. Duplicate gates
    seen = {}
    for ch in CHAPTERS:
        key = tuple(ch[EN]["gate"])
        if key in seen:
            errors.append(f"duplicate gate: {ch['file']} and {seen[key]}")
        seen[key] = ch["file"]

    # 4b. Appendix D must list every lab that a chapter points at.
    # A duplicated dict key once collapsed 21 rows into 4, silently.
    want = sorted({ch["lab"] for ch in CHAPTERS if ch.get("lab")})
    for lang in (EN, KO):
        idx = open(os.path.join(lang, "appendix-d-exercises.md"), encoding="utf-8").read()
        got = sorted(set(re.findall(r'\]\(\.\./(labs/[a-z0-9-]+\.html)', idx)))
        for lab in want:
            if lab not in got:
                errors.append(f"appendix D missing lab row: {lang} {lab}")
            elif not os.path.exists(lab):
                errors.append(f"appendix D points at a missing file: {lab}")
        for lab in got:
            if lab not in want:
                errors.append(f"appendix D lists a lab no chapter claims: {lang} {lab}")

    # 5. Korean typo guard and leftover terms in reference material
    for f in sorted(glob.glob("en/*.md")):
        if f.endswith("_sidebar.md"):
            continue
        for lineno, line in enumerate(open(f, encoding="utf-8"), 1):
            if f.endswith("WRITING.md"):
                continue
            if re.search(r'\bconsole\b', line, re.I):
                errors.append(f"vendor term console in {f}:{lineno}: {line.strip()}")

    # 6. Korean typo guard (ignore Bad: quote lines in WRITING.md)
    ko_bad = ["새는다", "깨끗히", "닿아야 안", "표현 두", "콘솔"]
    for f in sorted(glob.glob("ko/*.md")):
        for lineno, line in enumerate(open(f, encoding="utf-8"), 1):
            if f.endswith("WRITING.md") and line.strip().startswith(">"):
                continue
            for b in ko_bad:
                if b in line:
                    errors.append(f"ko typo/leftover '{b}' in {f}:{lineno}")

    if errors:
        print(f"LINT FAILED ({len(errors)} issue(s)):")
        for e in errors:
            print("  -", e)
        return 1
    print(f"LINT OK: 0 errors across {len(CHAPTERS)} chapters, {len(APPENDICES)+1} appendices, {len(TERMS)} glossary terms.")
    return 0

def main():
    for lang in (EN, KO):
        os.makedirs(lang, exist_ok=True)
        for ch in CHAPTERS:
            path = os.path.join(lang, ch["file"])
            if is_written(path):
                continue                     # prose is maintained by hand
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(chapter_stub(ch, lang))
        for app in APPENDICES:
            path = os.path.join(lang, app["file"])
            # Appendix D is an index, not prose. It must track the chapter
            # table on every run, so it is never treated as written.
            generated = app["file"] == "appendix-d-exercises.md"
            if not generated and is_written(path):
                continue
            with open(path, "w", encoding="utf-8") as fh:
                if generated:
                    fh.write(exercise_index(lang))
                else:
                    fh.write(appendix_stub(app, lang))
        gloss_path = os.path.join(lang, "appendix-a-glossary.md")
        # The glossary is generated from TERMS. Do not skip it.
        with open(gloss_path, "w", encoding="utf-8") as fh:
            fh.write(glossary(lang))
        with open(os.path.join(lang, "WRITING.md"), "w", encoding="utf-8") as fh:
            fh.write(writing(lang))
        with open(os.path.join(lang, "_sidebar.md"), "w", encoding="utf-8") as fh:
            fh.write(sidebar(lang))
        with open(os.path.join(lang, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(INDEX_TEMPLATE.format(
                lang=lang,
                search="검색" if lang == KO else "Search",
                nodata="결과 없음" if lang == KO else "No results",
                copy="복사" if lang == KO else "Copy"))
        print("%s: %d chapters + %d appendices + style guide" % (lang, len(CHAPTERS), len(APPENDICES) + 1))

    with open("index.html", "w", encoding="utf-8") as fh:
        fh.write(ROOT_INDEX)
    print("root: redirect to the default language")

    if "--check" in sys.argv:
        return lint()
    return 0

if __name__ == "__main__":
    sys.exit(main())
