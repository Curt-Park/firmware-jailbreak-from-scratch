#!/usr/bin/env python3
"""
build.py — regenerate every stub, both sidebars, the style guide and the glossary.

Jailbreak From Scratch is written in a controlled style (see WRITING.md):
short sentences, active voice, one word for one meaning. This file is the
single source of truth for titles, purpose sentences, coverage lists,
prerequisites and gates. Change it here, run it once, and both languages
stay in step.

    python3 build.py
"""
import os

# ---------------------------------------------------------------- languages --
EN, KO = "en", "ko"

BOOK = [
# --------------------------------------------------------------- part 0 -----
dict(file="ch00-01-what-is-jailbreak.md",
 en=dict(title="0.1 What jailbreaking is",
  purpose="This chapter defines jailbreaking and separates it from related ideas.",
  sections=[
    "Jailbreaking removes the restrictions that stop unsigned code.",
    "Rooting, custom firmware, and homebrew are related ideas. They are not the same.",
    "Jailbreaking is not a settings change. It is not an attack on an account.",
    "Owners, researchers, and archivists jailbreak for different reasons.",
    "A tethered break needs a computer at each boot.",
    "A persistent break survives a reboot without help."],
  prereq=[],
  gate=[
    "Define jailbreaking in one sentence.",
    "Name two ideas that people confuse with jailbreaking.",
    "Tell a tethered break from a persistent one."]),
 ko=dict(title="0.1 탈옥이란 무엇인가",
  purpose="이 장은 탈옥을 정의하고, 인접 개념과 분리합니다.",
  sections=[
    "탈옥은 서명되지 않은 코드를 막는 제한을 제거한다.",
    "루팅, 커스텀 펌웨어, 홈브루는 관련 개념이다. 서로 같지는 않다.",
    "탈옥은 설정 변경이 아니다. 계정 공격도 아니다.",
    "소유자, 연구자, 아카이브 담당자는 각자 다른 이유로 탈옥한다.",
    "테더드는 매 부팅마다 컴퓨터가 필요하다.",
    "영구형은 재부팅 뒤에도 도움 없이 살아남는다."],
  prereq=[],
  gate=[
    "탈옥을 한 문장으로 정의한다.",
    "탈옥과 혼동되는 개념 두 개를 말한다.",
    "테더드와 영구형을 구별해서 설명한다."])),
dict(file="ch00-02-trust-chain.md",
 en=dict(title="0.2 The trust chain and the defence layers",
  purpose="This chapter maps what a device trusts and what each layer defends.",
  sections=[
    "Boot starts in immutable ROM. Boot ends in userland.",
    "Each stage verifies the signature of the next stage.",
    "Rollback protection stops an old, signed image from returning.",
    "W^X, ASLR, and stack canaries defend at run time.",
    "A hypervisor adds one boundary below the kernel.",
    "Processes, jails, and sandboxes isolate programs from each other.",
    "No layer closes perfectly. Defence costs performance."],
  prereq=[],
  gate=[
    "Draw the boot chain of a device you own.",
    "Name one thing that W^X stops and one thing that it does not.",
    "Say why a layer is never closed perfectly."]),
 ko=dict(title="0.2 신뢰 사슬과 방어 계층",
  purpose="이 장은 기기가 무엇을 신뢰하는지, 각 계층이 무엇을 지키는지 그립니다.",
  sections=[
    "부팅은 불변 ROM에서 시작해서 유저랜드에서 끝난다.",
    "각 단계는 다음 단계의 서명을 검증한다.",
    "롤백 방지는 서명된 오래된 이미지의 복귀를 막는다.",
    "W^X, ASLR, 스택 카나리는 런타임 방어다.",
    "하이퍼바이저는 커널 아래에 경계를 하나 더 만든다.",
    "프로세스, 감옥, 샌드박스는 프로그램을 서로 격리한다.",
    "완벽하게 닫히는 계층은 없다. 방어에는 성능 비용이 따른다."],
  prereq=[],
  gate=[
    "소유한 기기 하나의 부팅 사슬을 그린다.",
    "W^X가 막는 것 하나와 막지 못하는 것 하나를 말한다.",
    "계층이 왜 완벽히 닫히지 못하는지 설명한다."])),
dict(file="ch00-03-scope-law-ethics.md",
 en=dict(title="0.3 Scope, law, and ethics",
  purpose="This chapter sets the boundaries of the book and of your work.",
  sections=[
    "Do research only on devices that you own or may use.",
    "Law and contract are different things. A warranty is not a crime.",
    "Rules differ by country. This book gives no legal advice.",
    "Coordinate a disclosure before you publish a finding.",
    "Never touch another person's device, account, or service.",
    "This book omits procedures for specific products."],
  prereq=[],
  gate=[
    "State the one assumption the whole book makes.",
    "List three things this book will not help you do.",
    "Say who you must contact before you publish a finding."]),
 ko=dict(title="0.3 범위, 법, 윤리",
  purpose="이 장은 책의 경계와 연구의 경계를 정합니다.",
  sections=[
    "연구는 소유했거나 사용 허가를 받은 기기에서만 한다.",
    "법과 계약은 다르다. 보증은 범죄가 아니다.",
    "규칙은 나라마다 다르다. 이 책은 법률 자문이 아니다.",
    "발견을 공개하기 전에 조정 절차를 밟는다.",
    "타인의 기기, 계정, 서비스에는 손대지 않는다.",
    "이 책은 특정 제품의 절차를 다루지 않는다."],
  prereq=[],
  gate=[
    "이 책 전체가 깔고 있는 가정 하나를 말한다.",
    "이 책으로 할 수 없는 일 세 가지를 나열한다.",
    "발견을 공개하기 전에 누구에게 연락해야 하는지 말한다."])),
# --------------------------------------------------------------- part I -----
dict(file="ch01-01-privilege.md",
 en=dict(title="1.1 Privilege levels and address spaces",
  purpose="This chapter separates privilege from address and shows how the MMU translates addresses.",
  sections=[
    "Kernel code runs in ring 0. User code runs in ring 3.",
    "ARM calls the same levels EL1 and EL0.",
    "The page table translates a virtual address to a physical address.",
    "The walk reads four levels: PML4, PDPT, PD, and PT.",
    "A large page maps megabytes in one entry.",
    "The direct map shows physical memory at a fixed offset.",
    "SMAP and SMEP keep user memory out of kernel access."],
  prereq=["ch00-02-trust-chain.md"],
  gate=[
    "Walk one virtual address through four levels by hand.",
    "Say what the direct map is for.",
    "Explain why a user process cannot read kernel memory."]),
 ko=dict(title="1.1 권한 수준과 주소 공간",
  purpose="이 장은 권한과 주소를 분리하고, MMU가 주소를 어떻게 번역하는지 보입니다.",
  sections=[
    "커널 코드는 링 0에서, 유저 코드는 링 3에서 실행된다.",
    "ARM은 같은 수준을 EL1과 EL0이라 부른다.",
    "페이지 테이블은 가상 주소를 물리 주소로 번역한다.",
    "워크는 PML4, PDPT, PD, PT의 네 단계를 읽는다.",
    "큰 페이지는 하나의 엔트리로 메가바이트를 매핑한다.",
    "직접 매핑은 물리 메모리를 고정 오프셋에 보여준다.",
    "SMAP과 SMEP는 유저 메모리를 커널 접근에서 막는다."],
  prereq=["ch00-02-trust-chain.md"],
  gate=[
    "가상 주소 하나를 손으로 네 단계 걸어 본다.",
    "직접 매핑이 왜 존재하는지 말한다.",
    "유저 프로세스가 커널 메모리를 왜 못 읽는지 설명한다."])),
dict(file="ch01-02-os-internals.md",
 en=dict(title="1.2 Processes, credentials, and isolation",
  purpose="This chapter shows what the kernel records about a process and where the boundaries sit.",
  sections=[
    "A process is one task with its own address space.",
    "The kernel keeps credentials: uid, gid, and capability bits.",
    "chroot, jails, and sandbox profiles are isolation units.",
    "A syscall is the door from user code to kernel code.",
    "The kernel validates syscall arguments at entry.",
    "A kernel object dies when its last reference dies."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "Name the credential fields that decide what a process may do.",
    "Say where a syscall argument is checked.",
    "Tell a jail from a sandbox in one sentence each."]),
 ko=dict(title="1.2 프로세스, 자격, 격리",
  purpose="이 장은 커널이 프로세스에 대해 무엇을 기록하는지, 경계가 어디인지 보입니다.",
  sections=[
    "프로세스는 자기 주소 공간을 가진 작업 하나다.",
    "커널은 uid, gid, capability 비트 같은 자격을 보관한다.",
    "chroot, 감옥, 샌드박스 프로필은 격리 단위다.",
    "syscall은 유저 코드에서 커널 코드로 가는 문이다.",
    "커널은 진입 지점에서 syscall 인자를 검증한다.",
    "커널 객체는 마지막 참조가 죽을 때 죽는다."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "프로세스가 무엇을 할 수 있는지를 정하는 자격 필드를 말한다.",
    "syscall 인자가 어디서 검사되는지 말한다.",
    "감옥과 샌드박스를 한 문장씩으로 구별한다."])),
dict(file="ch01-03-binary-formats.md",
 en=dict(title="1.3 Binary formats and code signing",
  purpose="This chapter shows how a loader decides what to run and what it checks.",
  sections=[
    "ELF, Mach-O, and PE describe segments in a header.",
    "Dynamic linking resolves symbols at load time.",
    "A signature covers a hash of the signed content.",
    "An encrypted update file adds one more key.",
    "The loader checks the signature. It checks nothing else.",
    "A file offset becomes an address at load time."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "Say what a signature proves and what it does not.",
    "Name one thing a loader does not verify.",
    "Turn a file offset into a loaded address once."]),
 ko=dict(title="1.3 바이너리 형식과 코드 서명",
  purpose="이 장은 로더가 무엇을 실행할지 어떻게 정하고 무엇을 검사하는지 보입니다.",
  sections=[
    "ELF, Mach-O, PE는 헤더에 세그먼트를 기술한다.",
    "동적 링킹은 로드 시점에 심볼을 해결한다.",
    "서명은 서명된 내용의 해시를 다룬다.",
    "암호화된 업데이트 파일은 키를 하나 더 더한다.",
    "로더는 서명을 검사한다. 그 외에는 검사하지 않는다.",
    "파일 오프셋은 로드 시점에 주소가 된다."],
  prereq=["ch01-01-privilege.md"],
  gate=[
    "서명이 증명하는 것과 증명하지 않는 것을 말한다.",
    "로더가 검증하지 않는 것 하나를 말한다.",
    "파일 오프셋 하나를 로드된 주소로 바꿔 본다."])),
dict(file="ch01-04-reverse-engineering.md",
 en=dict(title="1.4 How to read assembly",
  purpose="This chapter gives a procedure for reading disassembly.",
  sections=[
    "Registers pass arguments: rdi, rsi, rdx on x86-64; x0 to x7 on ARM64.",
    "A call pushes a return address on the stack.",
    "A prologue saves registers and makes a frame.",
    "Optimisation reorders and deletes code. Do not expect a line-by-line match.",
    "Load the binary in Ghidra. Export the functions. Rename as you learn.",
    "A patch diff shows intent. Compare before and after."],
  prereq=["ch01-03-binary-formats.md"],
  gate=[
    "Read one function and say what it does.",
    "Find the caller of one function.",
    "Recover one intent from a patch diff."]),
 ko=dict(title="1.4 어셈블리를 읽는 법",
  purpose="이 장은 디스어셈블리를 읽는 절차를 줍니다.",
  sections=[
    "인자는 레지스터로 전달된다. x86-64는 rdi, rsi, rdx. ARM64는 x0~x7.",
    "call은 반환 주소를 스택에 push한다.",
    "프롤로그는 레지스터를 저장하고 프레임을 만든다.",
    "최적화는 코드를 재배치하고 지운다. 줄 단위 일치는 기대하지 않는다.",
    "Ghidra에 바이너리를 올린다. 함수를 export한다. 알게 된 대로 이름을 바꾼다.",
    "패치 디핑은 의도를 보여준다. 이전과 이후를 비교한다."],
  prereq=["ch01-03-binary-formats.md"],
  gate=[
    "함수 하나를 읽고 기능을 말한다.",
    "함수 하나의 호출자를 찾는다.",
    "패치 디핑 하나에서 의도를 복원한다."])),
# -------------------------------------------------------------- part II -----
dict(file="ch02-01-vulnerability-classes.md",
 en=dict(title="2.1 Classes of vulnerability",
  purpose="This chapter names the bug classes so the rest of the book can use the names.",
  sections=[
    "Out-of-bounds access reads or writes past the object.",
    "Use-after-free touches memory that the allocator released.",
    "A double free releases one allocation twice.",
    "Type confusion reads one type as another type.",
    "An integer can overflow, truncate, or flip sign.",
    "Uninitialised memory keeps old data.",
    "A race changes state between a check and a use."],
  prereq=["ch01-02-os-internals.md"],
  gate=[
    "Give one example of each class from a public advisory.",
    "Tell use-after-free from double free.",
    "Say which class a dangling reference belongs to."]),
 ko=dict(title="2.1 취약점의 분류",
  purpose="이 장은 버그 분류에 이름을 붙여 책 전체가 그 이름을 쓰게 합니다.",
  sections=[
    "범위 밖 접근은 객체를 넘어 읽거나 쓴다.",
    "use-after-free는 할당자가 해제한 메모리를 건드린다.",
    "이중 해제는 하나의 할당을 두 번 해제한다.",
    "타입 혼동은 한 타입을 다른 타입으로 읽는다.",
    "정수는 넘치거나, 잘리거나, 부호가 뒤집힐 수 있다.",
    "초기화되지 않은 메모리는 옛 데이터를 그대로 가진다.",
    "레이스는 확인과 사용 사이에 상태를 바꾼다."],
  prereq=["ch01-02-os-internals.md"],
  gate=[
    "공개 자료에서 각 분류의 예를 하나씩 찾아낸다.",
    "use-after-free와 이중 해제를 구별한다.",
    "뜬 참조가 어느 분류인지 말한다."])),
dict(file="ch02-02-attack-surface.md",
 en=dict(title="2.2 How to map the attack surface",
  purpose="This chapter builds a map of what a device accepts and who can reach it.",
  sections=[
    "Parsers accept untrusted data: files, images, media, and packets.",
    "IPC brokers mediate between processes.",
    "A trust boundary leaks most often at a broker.",
    "An ioctl handler can lack a validator.",
    "Web content reaches the JS engine and the DOM bindings.",
    "Boot, update, and recovery paths hold the most privilege.",
    "Score each surface: reachability, privilege, and input control."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "Draw the surface map of one device you own.",
    "Name the most privileged parser in that map.",
    "Say which surface you would test first, and why."]),
 ko=dict(title="2.2 공격 표면을 그리는 법",
  purpose="이 장은 기기가 무엇을 받아들이고 누가 닿을 수 있는지 지도로 만듭니다.",
  sections=[
    "파서는 신뢰할 수 없는 데이터를 받는다. 파일, 이미지, 미디어, 패킷.",
    "IPC 브로커가 프로세스 사이를 중재한다.",
    "신뢰 경계는 브로커에서 가장 자주 새는다.",
    "ioctl 핸들러에 검증자가 없을 수 있다.",
    "웹 콘텐츠는 JS 엔진과 DOM 바인딩에 닿는다.",
    "부팅, 업데이트, 복구 경로가 가장 많은 권한을 가진다.",
    "각 표면에 점수를 매긴다. 도달성, 권한, 입력 통제."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "소유한 기기 하나의 표면 지도를 그린다.",
    "그 지도에서 가장 권한 있는 파서를 말한다.",
    "어느 표면을 먼저 시험할지, 왜인지 말한다."])),
dict(file="ch02-03-fuzzing-diffing.md",
 en=dict(title="2.3 Fuzzing and patch diffing",
  purpose="This chapter shows two ways to find bugs: feed inputs, or read fixes.",
  sections=[
    "A coverage-guided fuzzer mutates inputs and keeps the ones that reach new code.",
    "AFL++, libFuzzer, and honggfuzz are the usual engines.",
    "A harness defines the input: what is fixed and what is random.",
    "Triage each crash: unique, reproducible, and reachable.",
    "A patch diff describes the bug. Read the test that shipped with the fix.",
    "Regression corpora are public. Run them first."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "Write one harness for one parser you chose.",
    "Triage five crashes into unique buckets.",
    "Recover a trigger condition from one public fix."]),
 ko=dict(title="2.3 퍼징과 패치 디핑",
  purpose="이 장은 버그를 찾는 두 방법을 보입니다. 입력을 주입하거나, 수정본을 읽거나.",
  sections=[
    "커버리지 기반 퍼저는 입력을 변형하고 새 코드에 닿는 것만 남긴다.",
    "AFL++, libFuzzer, honggfuzz가 일반적인 엔진이다.",
    "하네스가 입력을 정의한다. 고정된 것과 무작위인 것.",
    "크래시를 분류한다. 고유한지, 재현되는지, 도달 가능한지.",
    "패치 디핑은 버그를 기술한다. 수정과 함께 배포된 테스트를 읽는다.",
    "회귀 테스트 코퍼스는 공개돼 있다. 그것부터 돌린다."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "고른 파서 하나로 하네스를 작성한다.",
    "크래시 다섯 개를 고유한 묶음으로 분류한다.",
    "공개 수정 하나에서 트리거 조건을 복원한다."])),
dict(file="ch02-04-crash-to-primitive.md",
 en=dict(title="2.4 From crash to primitive",
  purpose="This chapter grades a crash and shows the ladder from a fault to control.",
  sections=[
    "Grade a crash: read, write, or execute.",
    "Ask which values you control.",
    "A reproducible bug is a tool. A probabilistic bug needs statistics.",
    "A crash proves a missing patch. It does not prove exploitability.",
    "A silent run proves nothing when the oracle cannot see the bug.",
    "The ladder runs: leak, read, write, control.",
    "Keep a diagnostic order for the case where you are stuck."],
  prereq=["ch02-03-fuzzing-diffing.md"],
  gate=[
    "Grade one crash you found.",
    "Say which values in it you control.",
    "Name the four rungs of the ladder."]),
 ko=dict(title="2.4 크래시에서 프리미티브까지",
  purpose="이 장은 크래시에 등급을 매기고, 오류에서 제어까지의 사다리를 보입니다.",
  sections=[
    "크래시에 등급을 매긴다. 읽기, 쓰기, 실행.",
    "어떤 값을 통제하는지 묻는다.",
    "재현되는 버그는 도구다. 확률적 버그는 통계가 필요하다.",
    "크래시는 미패치를 증명한다. 익스플로잇 가능성은 증명하지 않는다.",
    "오라클이 볼 수 없는 버그에서 조용한 실행은 아무것도 증명하지 않는다.",
    "사다리는 유출, 읽기, 쓰기, 제어 순이다.",
    "막혔을 때의 진단 순서를 정해 둔다."],
  prereq=["ch02-03-fuzzing-diffing.md"],
  gate=[
    "직접 찾은 크래시 하나에 등급을 매긴다.",
    "그 안에서 통제하는 값이 무엇인지 말한다.",
    "사다리의 네 단을 말한다."])),
# ------------------------------------------------------------- part III -----
dict(file="ch03-01-heap.md",
 en=dict(title="3.1 Heap layout and shaping",
  purpose="This chapter shows how an allocator places objects and how you place yours.",
  sections=[
    "An allocator splits memory into size classes.",
    "A free list links the free blocks of one class.",
    "A spray allocates many objects of one class.",
    "Freed memory goes to the next allocation of the same class.",
    "A shaping plan places victim and filler objects in a known order.",
    "An isolated allocator splits classes. You can still shape within a class.",
    "A failed shape shows as a stale value or a silent miss."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "Say what a size class is.",
    "Place one victim between two fillers, on paper.",
    "Name the two symptoms of a failed shape."]),
 ko=dict(title="3.1 힙 배치와 셰이핑",
  purpose="이 장은 할당자가 객체를 어디 두는지, 우리가 우리 객체를 어디 두는지 보입니다.",
  sections=[
    "할당자는 메모리를 크기 클래스로 나눈다.",
    "free list는 한 클래스의 빈 블록을 잇는다.",
    "스프레이는 한 클래스의 객체를 많이 할당한다.",
    "해제된 메모리는 같은 클래스의 다음 할당으로 간다.",
    "셰이핑 계획은 피해자와 필러를 알 수 있는 순서에 둔다.",
    "격리된 할당자도 클래스를 나눈다. 클래스 안에서는 여전히 셰이핑할 수 있다.",
    "셰이핑 실패는 낡은 값이나 조용한 미스로 나타난다."],
  prereq=["ch02-01-vulnerability-classes.md"],
  gate=[
    "크기 클래스가 무엇인지 말한다.",
    "종이 위에서 피해자 하나를 필러 둘 사이에 배치한다.",
    "셰이핑 실패의 두 증상을 말한다."])),
dict(file="ch03-02-uaf-alias.md",
 en=dict(title="3.2 From use-after-free to type confusion",
  purpose="This chapter turns a dangling reference into a read-write primitive.",
  sections=[
    "A dangling reference points at freed memory.",
    "A spray reclaims the freed slot.",
    "A same-type spray gives logical values.",
    "A cross-type spray can give addresses.",
    "Promote an alias: read one field, then write one field.",
    "Map each property to its offset in the reclaimed object.",
    "If the alias gives only logical values, look for a cross-type reclaim."],
  prereq=["ch03-01-heap.md"],
  gate=[
    "Name the two reclaim strategies.",
    "Explain why a same-type alias cannot expose an address.",
    "Turn one alias into a read-only primitive."]),
 ko=dict(title="3.2 use-after-free에서 타입 혼동까지",
  purpose="이 장은 뜬 참조를 읽기-쓰기 프리미티브로 바꿉니다.",
  sections=[
    "뜬 참조는 해제된 메모리를 가리킨다.",
    "스프레이가 해제된 슬롯을 되찾는다.",
    "same-type 스프레이는 논리값을 준다.",
    "cross-type 스프레이는 주소를 줄 수 있다.",
    "별칭을 승격시킨다. 필드 하나를 읽고, 필드 하나를 쓴다.",
    "각 속성을 되찾은 객체의 오프셋에 대응시킨다.",
    "별칭이 논리값만 준다면 cross-type 재할당을 찾는다."],
  prereq=["ch03-01-heap.md"],
  gate=[
    "재할당 전략 두 가지를 말한다.",
    "same-type 별칭이 주소를 노출할 수 없는 이유를 설명한다.",
    "별칭 하나를 읽기 전용 프리미티브로 바꾼다."])),
dict(file="ch03-03-info-leak.md",
 en=dict(title="3.3 Information leaks and ASLR defeat",
  purpose="This chapter shows how to learn an address that the process will not tell you.",
  sections=[
    "Read a pointer as an integer, or as a double.",
    "A pointer read as a double lands near zero. It is a denormal.",
    "The leak gives one base. Compute the rest from known offsets.",
    "A partial overwrite changes only some bytes of an address.",
    "Timing, error messages, and string residue are leak channels.",
    "When the direct leak is closed, use a side channel."],
  prereq=["ch03-02-uaf-alias.md"],
  gate=[
    "Say why a pointer looks like a denormal.",
    "Turn one leaked pointer into a base and an offset.",
    "List three leak channels."]),
 ko=dict(title="3.3 정보 유출과 ASLR 무력화",
  purpose="이 장은 프로세스가 알려주지 않는 주소를 알아내는 법을 보입니다.",
  sections=[
    "포인터를 정수로 읽거나, double로 읽는다.",
    "double로 읽힌 포인터는 0 근처에 뜬다. denormal이다.",
    "유출은 베이스 하나를 준다. 나머지는 알려진 오프셋으로 계산한다.",
    "부분 덮어쓰기는 주소의 일부 바이트만 바꾼다.",
    "타이밍, 오류 메시지, 문자열 찌꺼기는 유출 채널이다.",
    "직접 유출이 막히면 부채널을 쓴다."],
  prereq=["ch03-02-uaf-alias.md"],
  gate=[
    "포인터가 denormal처럼 보이는 이유를 말한다.",
    "유출된 포인터 하나를 베이스와 오프셋으로 바꾼다.",
    "유출 채널 세 가지를 나열한다."])),
dict(file="ch03-04-control-flow.md",
 en=dict(title="3.4 Control-flow hijack and its defences",
  purpose="This chapter takes a write primitive and turns it into execution.",
  sections=[
    "Overwrite a return address, or a function pointer on the heap.",
    "ROP chains short instruction sequences that end in return.",
    "JOP jumps through pointers instead of returning.",
    "A gadget is a short sequence that ends in return.",
    "CFI limits indirect calls to allowed targets.",
    "PAC signs a pointer. CET tracks the stack.",
    "Data-only attacks change behaviour without redirecting control flow.",
    "No JIT means no writable code. Use existing code."],
  prereq=["ch03-03-info-leak.md"],
  gate=[
    "Chain three gadgets into one operation.",
    "Say what CFI stops and what PAC stops.",
    "Explain why a missing JIT removes one whole strategy."]),
 ko=dict(title="3.4 제어 흐름 탈취와 방어",
  purpose="이 장은 쓰기 프리미티브를 실행으로 바꿉니다.",
  sections=[
    "반환 주소나 힙의 함수 포인터를 덮어쓴다.",
    "ROP는 return으로 끝나는 짧은 명령열을 잇는다.",
    "JOP는 return 대신 포인터를 따라 건너뛴다.",
    "가젯은 return으로 끝나는 짧은 명령열이다.",
    "CFI는 간접 호출을 허용된 대상으로 제한한다.",
    "PAC는 포인터에 서명한다. CET는 스택을 추적한다.",
    "데이터 지향 공격은 제어 흐름을 옮기지 않고 동작을 바꾼다.",
    "JIT가 없으면 쓰기 가능한 코드도 없다. 있는 코드를 쓴다."],
  prereq=["ch03-03-info-leak.md"],
  gate=[
    "가젯 세 개를 하나의 연산으로 잇는다.",
    "CFI가 막는 것과 PAC가 막는 것을 말한다.",
    "JIT가 없으면 전략 하나가 통째로 사라지는 이유를 설명한다."])),
dict(file="ch03-05-sandbox-escape.md",
 en=dict(title="3.5 How to escape a sandbox",
  purpose="This chapter crosses from a sandboxed process to the rest of the system.",
  sections=[
    "A broker checks each request from the sandbox.",
    "The broker runs with more privilege than the sandbox.",
    "Attack the broker, or attack what the broker trusts.",
    "The kernel is reachable through syscalls, ioctls, and shared memory.",
    "The filesystem and system services are also routes.",
    "An escape gives you a process outside the sandbox. It does not give you the kernel."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "Name the two targets of an escape.",
    "Say which routes reach the kernel from a sandbox.",
    "State what an escape does and does not buy you."]),
 ko=dict(title="3.5 샌드박스를 탈출하는 법",
  purpose="이 장은 격리된 프로세스에서 시스템 나머지로 건너갑니다.",
  sections=[
    "브로커가 샌드박스의 모든 요청을 검사한다.",
    "브로커는 샌드박스보다 높은 권한으로 실행된다.",
    "브로커를 공격하거나, 브로커가 신뢰하는 것을 공격한다.",
    "커널은 syscall, ioctl, 공유 메모리로 닿는다.",
    "파일시스템과 시스템 서비스도 경로가 된다.",
    "탈출은 샌드박스 밖의 프로세스를 준다. 커널을 주지는 않는다."],
  prereq=["ch02-02-attack-surface.md"],
  gate=[
    "탈출의 표현 두 가지를 말한다.",
    "샌드박스에서 커널로 가는 경로를 말한다.",
    "탈출이 주는 것과 주지 않는 것을 말한다."])),
# -------------------------------------------------------------- part IV -----
dict(file="ch04-01-kernel-basics.md",
 en=dict(title="4.1 Kernel exploitation basics",
  purpose="This chapter moves the fight into kernel space and shows what changes.",
  sections=[
    "The kernel address space holds the direct map.",
    "KASLR randomises the kernel base at each boot.",
    "A kernel read needs a leak, then a walk.",
    "Structure offsets differ per build. Measure them. Record them.",
    "The kernel heap is small. A large spray can panic the system.",
    "A mistake can panic the console. Keep one attempt per boot."],
  prereq=["ch03-03-info-leak.md", "ch01-01-privilege.md"],
  gate=[
    "Say what changes when you move into kernel space.",
    "Recover one kernel base from one leak.",
    "Explain why a kernel spray is smaller than a user spray."]),
 ko=dict(title="4.1 커널 익스플로잇 기초",
  purpose="이 장은 싸움을 커널 공간으로 옮기고 무엇이 바뀌는지 보입니다.",
  sections=[
    "커널 주소 공간에 직접 매핑이 들어 있다.",
    "KASLR은 매 부팅마다 커널 베이스를 무작위화한다.",
    "커널 읽기는 유출 하나와 워크 하나가 필요하다.",
    "구조체 오프셋은 빌드마다 다르다. 측정하고 기록한다.",
    "커널 힙은 작다. 큰 스프레이는 시스템을 패닉 낼 수 있다.",
    "실수 한 번이 콘솔을 패닉 낼 수 있다. 부팅당 한 번만 시도한다."],
  prereq=["ch03-03-info-leak.md", "ch01-01-privilege.md"],
  gate=[
    "커널 공간으로 넘어가면 무엇이 바뀌는지 말한다.",
    "유출 하나에서 커널 베이스 하나를 복원한다.",
    "커널 스프레이가 유저 스프레이보다 작은 이유를 설명한다."])),
dict(file="ch04-02-privilege-escalation.md",
 en=dict(title="4.2 How to escalate privilege",
  purpose="This chapter changes what the kernel believes about your process.",
  sections=[
    "Credentials live in kernel structures.",
    "Set the uid to zero in the structure that the checks read.",
    "A jail exit walks the root vnode up to the real root.",
    "Security flags gate the operations that the flags name.",
    "A signature check dies at its verifier, not at its file.",
    "Change the least that achieves the goal.",
    "Verify with a syscall. Do not verify with an assumption."],
  prereq=["ch04-01-kernel-basics.md"],
  gate=[
    "Name the four classic patches of a jailbreak.",
    "Say which check each patch defeats.",
    "Verify one escalation with one syscall."]),
 ko=dict(title="4.2 권한을 상승시키는 법",
  purpose="이 장은 커널이 프로세스에 대해 믿는 내용을 바꿉니다.",
  sections=[
    "자격은 커널 구조체 안에 산다.",
    "검사가 읽는 구조체에서 uid를 0으로 만든다.",
    "감옥 탈출은 루트 vnode를 진짜 루트까지 거슬러 올린다.",
    "보안 플래그는 자기 이름 붙인 동작을 제어한다.",
    "서명 검사는 파일이 아니라 검증자에서 죽는다.",
    "목적을 달성하는 최소한만 바꾼다.",
    "syscall로 검증한다. 가정으로 검증하지 않는다."],
  prereq=["ch04-01-kernel-basics.md"],
  gate=[
    "탈옥의 고전적인 패치 네 가지를 말한다.",
    "각 패치가 어떤 검사를 무력화하는지 말한다.",
    "상승 하나를 syscall 하나로 검증한다."])),
dict(file="ch04-03-payload.md",
 en=dict(title="4.3 Payload delivery and persistence",
  purpose="This chapter moves code onto the device and decides what stays.",
  sections=[
    "Run from memory when you can. Writing to disk is more visible.",
    "A loader gives you execution. The loader needs a hole.",
    "Persistence costs recovery time, detection risk, and brick risk.",
    "A tethered chain re-runs at each boot.",
    "Transport is a network socket, a USB drive, or a save file."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "Name three transports and their requirements.",
    "List the three prices of persistence.",
    "Say when you would choose memory over disk."]),
 ko=dict(title="4.3 페이로드 전달과 지속성",
  purpose="이 장은 코드를 기기에 옮기고 무엇이 남을지 정합니다.",
  sections=[
    "될 수 있으면 메모리에서 실행한다. 디스크 기록은 더 눈에 띈다.",
    "로더가 실행을 준다. 로더에는 구멍이 필요하다.",
    "지속성은 복구 시간, 탐지 위험, 벽돌 위험의 비용을 낸다.",
    "테더드 체인은 매 부팅마다 다시 돈다.",
    "전송 수단은 네트워크 소켓, USB 드라이브, 세이브 파일이다."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "전송 수단 세 가지와 조건을 말한다.",
    "지속성의 세 가지 대가를 나열한다.",
    "디스크보다 메모리를 고를 때를 말한다."])),
dict(file="ch04-04-post-exploitation.md",
 en=dict(title="4.4 Tools after the break",
  purpose="This chapter builds the tools that make the next day easier.",
  sections=[
    "A debug server reads and writes memory on request.",
    "Kernel logs and hooks record behaviour.",
    "Manage patches: check the original bytes, apply in order, roll back cleanly.",
    "Automate the repeated parts. Keep the emergency path manual.",
    "A tool that stops reporting is a dead tool. Watch for silence."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "State the patch rule about order.",
    "Name the failure mode of a tool that hangs.",
    "Design one rollback for one patch."]),
 ko=dict(title="4.4 탈옥 후의 도구",
  purpose="이 장은 다음 날을 쉽게 만드는 도구를 만듭니다.",
  sections=[
    "디버그 서버는 요청에 따라 메모리를 읽고 쓴다.",
    "커널 로그와 훅이 동작을 기록한다.",
    "패치를 관리한다. 원본을 확인하고, 순서대로 적용하고, 깨끗히 되돌린다.",
    "반복되는 부분을 자동화한다. 비상 경로는 수동으로 둔다.",
    "보고를 멈춘 도구는 죽은 도구다. 침묵을 주시한다."],
  prereq=["ch04-02-privilege-escalation.md"],
  gate=[
    "패치 순서 규칙을 말한다.",
    "멈춘 도구의 고장 양상을 말한다.",
    "패치 하나의 롤백을 설계한다."])),
# --------------------------------------------------------------- part V -----
dict(file="ch05-01-lab.md",
 en=dict(title="5.1 How to build a lab",
  purpose="This chapter sets up a safe place to be wrong.",
  sections=[
    "Choose hardware you can break without loss.",
    "Keep the lab device off any account you value.",
    "An emulator teaches structure. It does not teach behaviour.",
    "Snapshot before each run.",
    "Isolate the network. Serve the pages yourself.",
    "Collect logs and evidence from the first day."],
  prereq=["ch00-03-scope-law-ethics.md"],
  gate=[
    "List what the lab device must never touch.",
    "State one thing an emulator cannot teach you.",
    "Write one recovery procedure for one mistake."]),
 ko=dict(title="5.1 실험실을 만드는 법",
  purpose="이 장은 틀려도 안전한 장소를 만듭니다.",
  sections=[
    "잃어도 손해 없는 하드웨어를 고른다.",
    "실험용 기기를 아까운 계정에서 떼어 놓는다.",
    "에뮬레이터는 구조를 가르친다. 동작은 가르치지 못한다.",
    "매 실행 전에 스냅숏을 뜬다.",
    "네트워크를 격리한다. 페이지는 직접 서빙한다.",
    "첫날부터 로그와 증거를 모은다."],
  prereq=["ch00-03-scope-law-ethics.md"],
  gate=[
    "실험용 기기가 절대 닿아야 안 되는 것을 나열한다.",
    "에뮬레이터가 가르칠 수 없는 것 하나를 말한다.",
    "실수 하나에 대한 복구 절차를 하나 쓴다."])),
dict(file="ch05-02-evidence.md",
 en=dict(title="5.2 Reproducibility and evidence",
  purpose="This chapter makes results that other people can check.",
  sections=[
    "Record each offset with its source and a verification flag.",
    "Write each run as: what you did, what happened, what you conclude.",
    "Keep inconclusive and failed apart.",
    "A regression test guards a fixed bug.",
    "Keep the raw output. Summarise later."],
  prereq=["ch05-01-lab.md"],
  gate=[
    "Record one offset with its source.",
    "Write one run in the three-part format.",
    "Name one experiment that can never conclude, and say why."]),
 ko=dict(title="5.2 재현성과 증거",
  purpose="이 장은 다른 사람이 확인할 수 있는 결과를 만듭니다.",
  sections=[
    "오프셋마다 출처와 검증 플래그를 함께 기록한다.",
    "실행마다 세 부분으로 쓴다. 무엇을 했고, 무슨 일이 일어났고, 무엇이라 결론 내는지.",
    "판별 불가와 실패를 분리해 둔다.",
    "회귀 테스트는 고쳐진 버그를 지킨다.",
    "원본 출력을 보존한다. 요약은 나중에 한다."],
  prereq=["ch05-01-lab.md"],
  gate=[
    "오프셋 하나를 출처와 함께 기록한다.",
    "세 부분 형식으로 실행 하나를 기록한다.",
    "결론이 영원히 나올 수 없는 실험 하나를 말하고, 그 이유를 말한다."])),
dict(file="ch05-03-chain-integration.md",
 en=dict(title="5.3 Chain integration",
  purpose="This chapter joins the stages into one working chain.",
  sections=[
    "Define the interface between stages before you build the stages.",
    "Diagnose by stage: which one stopped?",
    "A chain binds to one firmware build.",
    "Tethered buys safety. Persistent buys convenience.",
    "Keep the partial results. They are assets."],
  prereq=["ch05-02-evidence.md"],
  gate=[
    "Write one interface contract between two stages.",
    "Name the stage that died, from one log line.",
    "Say what binds a chain to one build."]),
 ko=dict(title="5.3 체인 통합",
  purpose="이 장은 단계들을 하나의 작동하는 체인으로 잇습니다.",
  sections=[
    "단계를 만들기 전에 단계 사이 인터페이스를 정의한다.",
    "단계별로 진단한다. 어느 단계가 멈췄는가.",
    "체인은 하나의 펌웨어 빌드에 묶인다.",
    "테더드는 안전을 산다. 영구형은 편의를 산다.",
    "부분 결과를 버리지 않는다. 자산이다."],
  prereq=["ch05-02-evidence.md"],
  gate=[
    "두 단계 사이의 인터페이스 계약을 하나 쓴다.",
    "로그 한 줄에서 죽은 단계를 찾아낸다.",
    "체인이 빌드 하나에 묶이는 이유를 말한다."])),
# -------------------------------------------------------------- part VI -----
dict(file="ch06-01-bootloader.md",
 en=dict(title="6.1 Bootloaders and secure boot bypass",
  purpose="This chapter studies the first trust boundary.",
  sections=[
    "Secure boot verifies each stage from ROM to the OS.",
    "Most bypasses start in an implementation mistake, not in the design.",
    "Recovery modes often load with fewer checks.",
    "Downgrade protection keeps old images out.",
    "Retire a key and every image it signed dies."],
  prereq=["ch00-02-trust-chain.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "Draw one secure boot chain and mark one weak stage.",
    "Say why a recovery mode is a favourite target.",
    "Name what a key retirement destroys."]),
 ko=dict(title="6.1 부트로더와 안전 부팅 우회",
  purpose="이 장은 첫 번째 신뢰 경계를 연구합니다.",
  sections=[
    "안전 부팅은 ROM부터 OS까지 각 단계를 검증한다.",
    "우회는 대부분 설계가 아니라 구현 실수에서 시작된다.",
    "복구 모드는 검사가 적은 상태로 로드되는 일이 많다.",
    "다운그레이드 방지는 오래된 이미지를 막는다.",
    "키를 폐기하면 그 키가 서명한 이미지 전체가 죽는다."],
  prereq=["ch00-02-trust-chain.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "안전 부팅 사슬 하나를 그리고 약한 단계를 표시한다.",
    "복구 모드가 왜 인기 표적인지 말한다.",
    "키 폐기가 파괴하는 것을 말한다."])),
dict(file="ch06-02-browser.md",
 en=dict(title="6.2 Browser engine exploitation",
  purpose="This chapter follows one input from a page to the kernel.",
  sections=[
    "The renderer parses untrusted content in its own process.",
    "A JIT turns trusted bytecode into code. No JIT changes the plan.",
    "The renderer asks a broker for anything privileged.",
    "The chain runs renderer, broker, then kernel.",
    "Mitigations stack. Each one shrinks the window.",
    "A public case teaches design, not only technique."],
  prereq=["ch03-04-control-flow.md", "ch03-05-sandbox-escape.md"],
  gate=[
    "Draw the process chain for one page load.",
    "Say how a missing JIT changes the strategy.",
    "Name the broker in one public engine."]),
 ko=dict(title="6.2 브라우저 엔진 익스플로잇",
  purpose="이 장은 입력 하나가 페이지에서 커널까지 가는 길을 따라갑니다.",
  sections=[
    "렌더러는 신뢰할 수 없는 콘텐츠를 자기 프로세스 안에서 파싱한다.",
    "JIT는 신뢰된 바이트코드를 코드로 바꾼다. JIT가 없으면 계획이 바뀐다.",
    "렌더러는 권한이 필요한 일을 브로커에게 부탁한다.",
    "사슬은 렌더러, 브로커, 커널 순으로 달린다.",
    "완화기법은 쌓인다. 하나하나가 창을 줄인다.",
    "공개 사례는 기법만이 아니라 설계를 가르친다."],
  prereq=["ch03-04-control-flow.md", "ch03-05-sandbox-escape.md"],
  gate=[
    "페이지 로드 하나의 프로세스 사슬을 그린다.",
    "JIT가 없을 때 전략이 어떻게 바뀌는지 말한다.",
    "공개 엔진 하나에서 브로커를 찾아 말한다."])),
dict(file="ch06-03-kernel-uaf.md",
 en=dict(title="6.3 From kernel use-after-free to root",
  purpose="This chapter runs one bug all the way to privilege.",
  sections=[
    "A race gives two threads one object.",
    "Widen the window with scheduling or with memory pressure.",
    "Shape the kernel heap around the free.",
    "Land the victim object in the freed slot.",
    "Connect the primitive to a credential change.",
    "Stabilise. Retry on failure. Keep the log."],
  prereq=["ch04-01-kernel-basics.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "Draw one race window, before and after widening.",
    "Name the object you place and the slot you aim at.",
    "Say what you do when the attempt fails."]),
 ko=dict(title="6.3 커널 use-after-free에서 루트까지",
  purpose="이 장은 버그 하나를 권한까지 끝까지 달립니다.",
  sections=[
    "레이스는 두 스레드에게 객체 하나를 준다.",
    "스케줄링이나 메모리 압박으로 창을 넓힌다.",
    "해제 지점을 중심으로 커널 힙을 셰이핑한다.",
    "피해자 객체를 해제된 슬롯에 착지시킨다.",
    "프리미티브를 자격 변경으로 잇는다.",
    "안정화한다. 실패하면 다시 시도한다. 로그는 남긴다."],
  prereq=["ch04-01-kernel-basics.md", "ch04-02-privilege-escalation.md"],
  gate=[
    "넓히기 전후의 레이스 창을 하나 그린다.",
    "배치하는 객체와 겨냥하는 슬롯을 말한다.",
    "시도가 실패했을 때 할 일을 말한다."])),
# ------------------------------------------------------------- appendices ---
dict(file="appendix-b-toolchain.md",
 en=dict(title="B. Tools and environment",
  purpose="This appendix lists the tools each part assumes.",
  sections=[
    "Debuggers: gdb, lldb, kernel debugging.",
    "Reverse engineering: Ghidra, IDA, Binary Ninja.",
    "Fuzzing: AFL++, libFuzzer, honggfuzz.",
    "Emulation: QEMU, Unicorn.",
    "Exploit writing: pwntools, ROPgadget.",
    "Building: cross toolchains, buildroot."],
  prereq=[],
  gate=[
    "Install one tool per line above.",
    "Run each tool once on a file you own."]),
 ko=dict(title="B. 도구와 환경",
  purpose="이 부록은 각 부분이 전제하는 도구를 나열합니다.",
  sections=[
    "디버거: gdb, lldb, 커널 디버깅.",
    "리버싱: Ghidra, IDA, Binary Ninja.",
    "퍼징: AFL++, libFuzzer, honggfuzz.",
    "에뮬레이션: QEMU, Unicorn.",
    "익스플로잇 작성: pwntools, ROPgadget.",
    "빌드: 크로스 툴체인, buildroot."],
  prereq=[],
  gate=[
    "위 각 줄의 도구를 하나씩 설치한다.",
    "소유한 파일에서 각 도구를 한 번씩 돌린다."])),
dict(file="appendix-c-reading.md",
 en=dict(title="C. Further reading",
  purpose="This appendix points to the material the book draws on.",
  sections=[
    "Books: OS internals, compilers, exploitation.",
    "Papers: heap shaping, JIT attacks, CFI.",
    "Blogs: Project Zero and research-team write-ups.",
    "Public corpora: regression tests and fuzzing corpora.",
    "Courses and conference talks."],
  prereq=[],
  gate=[
    "Read one item per line above.",
    "Cite one of them from your own notes."]),
 ko=dict(title="C. 더 읽을거리",
  purpose="이 부록은 책이 기대하는 자료로 향하게 합니다.",
  sections=[
    "책: OS 내부, 컴파일러, 익스플로잇.",
    "논문: 힙 셰이핑, JIT 공격, CFI.",
    "블로그: Project Zero와 연구팀 writeup.",
    "공개 코퍼스: 회귀 테스트와 퍼징 코퍼스.",
    "강의와 컨퍼런스 발표."],
  prereq=[],
  gate=[
    "위 각 줄의 자료를 하나씩 읽는다.",
    "자기 노트에서 그중 하나를 인용해 본다."])),
dict(file="appendix-d-exercises.md",
 en=dict(title="D. Exercise index",
  purpose="Each chapter gate lists its exercises. This index will tabulate them.",
  sections=[
    "The gate of each chapter holds its exercises.",
    "The index will tabulate: chapter, exercise, time.",
    "Until the prose is written, use the gates as the index."],
  prereq=[],
  gate=[
    "Open any chapter. Read its gate. Those are the exercises."]),
 ko=dict(title="D. 실습 색인",
  purpose="각 장의 검문소가 실습을 담습니다. 이 색인은 그것을 정리할 것입니다.",
  sections=[
    "각 장의 검문소가 그 장의 실습을 담는다.",
    "색인은 장, 실습, 소요 시간을 표로 정리할 것이다.",
    "본문이 쓰이기 전까지는 검문소를 색인으로 쓴다."],
  prereq=[],
  gate=[
    "아무 장이나 열어 검문소를 읽는다. 그것이 실습이다."])),
]

PARTS = [
 ("ch00-01-what-is-jailbreak.md", "0 · Orientation", "0 · 오리엔테이션"),
 ("ch01-01-privilege.md",         "I · Foundations",   "I · 기초"),
 ("ch02-01-vulnerability-classes.md", "II · Finding bugs", "II · 버그 찾기"),
 ("ch03-01-heap.md",              "III · Exploitation", "III · 익스플로잇"),
 ("ch04-01-kernel-basics.md",     "IV · The kernel",    "IV · 커널"),
 ("ch05-01-lab.md",               "V · Practice",       "V · 실전"),
 ("ch06-01-bootloader.md",        "VI · Case studies",  "VI · 사례 연구"),
 ("appendix-a-glossary.md",       "Appendices",          "부록"),
]

BYFILE = {c["file"]: c for c in BOOK}
ORDER = [c["file"] for c in BOOK]

HEAD = {EN: "Jailbreak From Scratch", KO: "Jailbreak From Scratch"}
HOME = {EN: "Introduction", KO: "들어가며"}
STYLE = {EN: "Style guide", KO: "집필 규칙"}

STATUS = {
 EN: "> Status: outline. The prose is not written.",
 KO: "> 상태: 개요. 본문은 아직 집필 전입니다.",
}
LABEL = {
 EN: dict(purpose="## Purpose", covers="## What this chapter covers",
          before="## Before you read",
          before_note="Read these chapters first:",
          gate="## Gate", gate_note="Close the chapter when you can:"),
 KO: dict(purpose="## 목적", covers="## 이 장에서 다루는 것",
          before="## 먼저 읽을 것",
          before_note="다음 장을 먼저 읽으세요:",
          gate="## 검문소", gate_note="다음을 할 수 있으면 이 장을 통과합니다:"),
}

# --------------------------------------------------------------- glossary ---
TERMS = [
 ("jailbreak",    EN, "to remove the restrictions that stop unsigned code", KO, "서명되지 않은 코드를 막는 제한을 제거하는 일"),
 ("jail",         EN, "the kernel structure that limits a process", KO, "프로세스를 제한하는 커널 구조"),
 ("sandbox",      EN, "a policy profile that limits what a process may reach", KO, "프로세스가 닿을 수 있는 것을 제한하는 정책 프로필"),
 ("virtual address", EN, "a number a process uses", KO, "프로세스가 쓰는 번호"),
 ("physical address", EN, "a location in RAM", KO, "RAM 안의 위치"),
 ("page table",  EN, "the structure that translates virtual to physical", KO, "가상을 물리로 번역하는 구조"),
 ("page walk",    EN, "to read a page table from root to leaf", KO, "페이지 테이블을 루트에서 잎까지 읽는 일"),
 ("direct map",   EN, "the kernel window that shows physical memory at a fixed offset", KO, "물리 메모리를 고정 오프셋에 보여주는 커널의 창"),
 ("syscall",      EN, "the door from user code to kernel code", KO, "유저 코드에서 커널 코드로 가는 문"),
 ("credential",   EN, "the kernel record of who a process acts as", KO, "프로세스가 누구인지에 대한 커널의 기록"),
 ("use-after-free", EN, "use of memory after the allocator frees it", KO, "할당자가 해제한 뒤의 메모리를 쓰는 일"),
 ("out-of-bounds", EN, "access outside the object bounds", KO, "객체 범위 밖의 접근"),
 ("double free",  EN, "two frees of one allocation", KO, "하나의 할당을 두 번 해제하는 일"),
 ("type confusion", EN, "to read one type as another", KO, "한 타입을 다른 타입으로 읽는 일"),
 ("race",         EN, "state that changes between a check and a use", KO, "확인과 사용 사이에 바뀌는 상태"),
 ("primitive",     EN, "a capability an exploit gives: read, write, or control", KO, "익스플로잇이 주는 능력: 읽기, 쓰기, 제어"),
 ("leak",          EN, "to learn a secret value from the target", KO, "대상으로부터 비밀 값을 알아내는 일"),
 ("ASLR",          EN, "random placement of memory regions at load", KO, "로드 시 메모리 영역을 무작위로 배치하는 것"),
 ("KASLR",         EN, "ASLR for kernel memory", KO, "커널 메모리에 대한 ASLR"),
 ("W^X",           EN, "memory is writable or executable, never both", KO, "메모리는 쓰거나 실행하거나, 둘은 안 된다"),
 ("CFI",           EN, "checks that limit indirect calls to allowed targets", KO, "간접 호출을 허용된 대상으로 제한하는 검사"),
 ("PAC",            EN, "a signature bound to one pointer", KO, "포인터 하나에 묶인 서명"),
 ("spray",          EN, "to allocate many objects to control a free slot", KO, "빈 슬롯을 잡으려고 객체를 많이 할당하는 일"),
 ("shaping",        EN, "to arrange heap objects before a trigger", KO, "트리거 전에 힙 객체를 배치하는 일"),
 ("gadget",         EN, "a short instruction sequence that ends in return", KO, "return으로 끝나는 짧은 명령열"),
 ("ROP",            EN, "execution by chaining gadgets", KO, "가젯을 잇는 방식의 실행"),
 ("payload",        EN, "the code that runs after the break", KO, "탈옥 뒤에 실행되는 코드"),
 ("loader",         EN, "the component that starts the payload", KO, "페이로드를 시작하는 구성 요소"),
 ("tethered",       EN, "needs a computer at each boot", KO, "매 부팅마다 컴퓨터가 필요한 것"),
 ("persistent",     EN, "survives a reboot without help", KO, "재부팅 뒤에도 도움 없이 살아남는 것"),
 ("panic",           EN, "an unrecoverable kernel error that stops the system", KO, "시스템을 멈추는 복구 불가능한 커널 오류"),
]

# ---------------------------------------------------------- writing rules ---
RULES = [
 (EN, "Write short sentences.",
     EN, "One sentence gives one fact. Do not go over twenty words.",
     EN, "The allocator frees the object when the last reference dies, and a dangling reference still points at the freed slot.",
     EN, "The last reference dies. The allocator frees the object. A dangling reference still points at the slot."),
 (EN, "Use the active voice.",
     EN, "Say who does the thing.",
     EN, "The page table is read by the walk.",
     EN, "The walk reads the page table."),
 (EN, "Use the present tense and the imperative.",
     EN, "Write what code does in the present. Write steps as commands.",
     EN, "The offset would then be added by the reader.",
     EN, "Add the offset. Read the field."),
 (EN, "Use one word for one meaning.",
     EN, "The glossary fixes each word. Do not swap in a synonym.",
     EN, "The heap spray, also called a heap flood or mass allocation,",
     EN, "The spray allocates many objects of one size class."),
 (EN, "Write steps that a reader can verify.",
     EN, "Each step ends in a check.",
     EN, "Familiarise yourself with the allocator.",
     EN, "Allocate two objects. Free the first. Read the second."),
 (EN, "Keep symbols out of prose.",
     EN, "Use words where words work. Symbols stay in code and in addresses.",
     EN, "leak → read → write → control",
     EN, "The ladder runs leak, read, write, control."),
 (EN, "Put the topic first.",
     EN, "Start with the thing you describe.",
     EN, "After the boot chain completes, the kernel starts.",
     EN, "The boot chain completes. The kernel starts."),
 (EN, "Keep paragraphs short.",
     EN, "Stop at five sentences.",
     EN, None, EN, None),
 (EN, "Start each chapter with a purpose sentence.",
     EN, "One sentence. What the chapter does.",
     EN, None, EN, None),
 (EN, "State what is missing.",
     EN, "A stub says it is a stub. An open question says it is open.",
     EN, None, EN, None),
]

RULES_KO = [
 (KO, "짧은 문장을 쓴다.",
     KO, "한 문장에 사실 하나. 스무 단어를 넘지 않는다.",
     KO, "마지막 참조가 죽으면 할당자가 객체를 해제하고, 뜬 참조는 해제된 슬롯을 계속 가리키게 된다.",
     KO, "마지막 참조가 죽는다. 할당자가 객체를 해제한다. 뜬 참조는 슬롯을 계속 가리킨다."),
 (KO, "능동태를 쓴다.",
     KO, "누가 했는지 말한다.",
     KO, "페이지 테이블은 워크에서 읽힌다.",
     KO, "워크가 페이지 테이블을 읽는다."),
 (KO, "현재형과 명령형을 쓴다.",
     KO, "코드가 하는 일은 현재형으로, 절차는 명령으로 쓴다.",
     KO, "그런 다음 오프셋이 읽는 쪽에 더해질 것이다.",
     KO, "오프셋을 더한다. 필드를 읽는다."),
 (KO, "한 단어에 하나의 뜻만 둔다.",
     KO, "용어집이 단어를 고정한다. 동의어로 바꾸지 않는다.",
     KO, "힙 스프레이(흔히 힙 플러드, 대량 할당이라고도 한다)는",
     KO, "스프레이는 한 크기 클래스의 객체를 많이 할당한다."),
 (KO, "독자가 확인할 수 있는 절차를 쓴다.",
     KO, "각 단계는 확인으로 끝난다.",
     KO, "할당자를 충분히 이해하도록 한다.",
     KO, "객체 두 개를 할당한다. 첫째를 해제한다. 둘째를 읽는다."),
 (KO, "문장에는 기호를 쓰지 않는다.",
     KO, "말로 되는 곳에는 말을 쓴다. 기호는 코드와 주소에만 남는다.",
     KO, "유출 → 읽기 → 쓰기 → 제어",
     KO, "사다리는 유출, 읽기, 쓰기, 제어 순이다."),
 (KO, "주제를 앞세운다.",
     KO, "설명하는 것으로 문장을 시작한다.",
     KO, "부팅 사슬이 끝난 뒤에 커널이 시작된다.",
     KO, "부팅 사슬이 끝난다. 커널이 시작된다."),
 (KO, "단락을 짧게 유지한다.",
     KO, "다섯 문장에서 멈춘다.",
     None, None, None, None),
 (KO, "각 장을 목적 문장으로 시작한다.",
     KO, "한 문장으로. 그 장이 무엇을 하는지.",
     None, None, None, None),
 (KO, "빠진 것을 밝힌다.",
     KO, "개요는 개요라고 쓴다. 열린 질문은 열렸다고 쓴다.",
     None, None, None, None),
]

# ----------------------------------------------------------------- output ---
def slug_title(ch, lang):
    return ch[lang]["title"]

def render_prereq(ch, lang):
    out = []
    for f in ch[lang]["prereq"]:
        out.append("- %s" % BYFILE[f][lang]["title"])
    return out

def stub(ch, lang):
    d = ch[lang]
    L = LABEL[lang]
    lines = []
    lines.append("# %s" % d["title"])
    lines.append("")
    lines.append(STATUS[lang])
    lines.append("")
    lines.append(L["purpose"])
    lines.append("")
    lines.append(d["purpose"])
    lines.append("")
    lines.append(L["covers"])
    lines.append("")
    lines.extend("- " + s for s in d["sections"])
    lines.append("")
    lines.append(L["before"])
    lines.append("")
    if d["prereq"]:
        lines.append(L["before_note"])
        lines.append("")
        lines.extend(render_prereq(ch, lang))
    else:
        lines.append({EN: "None. This is an entry point.", KO: "없다. 이 장이 시작점이다."}[lang])
    lines.append("")
    lines.append(L["gate"])
    lines.append("")
    lines.append(L["gate_note"])
    lines.append("")
    lines.extend("- " + g for g in d["gate"])
    lines.append("")
    return "\n".join(lines)

def sidebar(lang):
    out = ['<div class="lang"><a id="lang-en" href="#/en/README.md">English</a>'
           '<a id="lang-ko" href="#/ko/README.md">한국어</a></div>', "",
           "- [%s](README.md)" % HOME[lang],
           "- [%s](WRITING.md)" % STYLE[lang], ""]
    for f in ORDER:
        for pf, en_part, ko_part in PARTS:
            if pf == f:
                out.append("")
                out.append('<span class="part">%s</span>' % (en_part if lang == EN else ko_part))
                out.append("")
                break
        out.append("- [%s](%s)" % (BYFILE[f][lang]["title"], f))
    out.append("")
    return "\n".join(out)

def glossary(lang):
    lines = []
    lines.append({EN: "# A. Glossary", KO: "# A. 용어집"}[lang])
    lines.append("")
    lines.append({EN: "One term, one meaning. This table fixes the words the book uses.",
                  KO: "한 용어에 하나의 뜻. 이 표가 책이 쓰는 단어를 고정한다."}[lang])
    lines.append("")
    if lang == EN:
        lines.append("| Term | Meaning |")
        lines.append("|---|---|")
        for t in TERMS:
            lines.append("| **%s** | %s |" % (t[0], t[2]))
    else:
        lines.append("| 용어 | 뜻 |")
        lines.append("|---|---|")
        for t in TERMS:
            lines.append("| **%s** | %s |" % (t[0], t[4]))
    lines.append("")
    lines.append({EN: "A code name can differ. `prison` in a listing is a `jail` here.",
                  KO: "코드의 이름은 다를 수 있다. 코드의 `prison`은 이 책의 `jail`(감옥)이다."}[lang])
    lines.append("")
    return "\n".join(lines)

def writing(lang):
    rules = RULES if lang == EN else RULES_KO
    lines = []
    lines.append("# %s" % (STYLE[lang]))
    lines.append("")
    lines.append({EN: "This book is written in a controlled style. The rules keep the text short, clear, and consistent.",
                  KO: "이 책은 통제된 문체로 쓰인다. 규칙이 글을 짧고, 명료하고, 일관되게 유지한다."}[lang])
    lines.append("")
    n = 0
    for r in rules:
        n += 1
        lines.append("## %d. %s" % (n, r[1]))
        lines.append("")
        lines.append(r[3] if r[3] else "")
        lines.append("")
        if r[5]:
            lines.append({EN: "Bad:", KO: "나쁨:"}[lang])
            lines.append("")
            lines.append("> %s" % r[5])
            lines.append("")
            lines.append({EN: "Good:", KO: "좋음:"}[lang])
            lines.append("")
            lines.append("> %s" % r[7])
            lines.append("")
    lines.append({EN: "The [glossary](appendix-a-glossary.md) fixes the words. Change the glossary before you change your wording.",
                  KO: "[용어집](appendix-a-glossary.md)이 단어를 고정한다. 문장을 고치기 전에 용어집을 고친다."}[lang])
    lines.append("")
    return "\n".join(lines)

def main():
    for lang in (EN, KO):
        os.makedirs(lang, exist_ok=True)
        for ch in BOOK:
            with open(os.path.join(lang, ch["file"]), "w", encoding="utf-8") as fh:
                fh.write(stub(ch, lang))
        # glossary replaces the appendix-a stub
        with open(os.path.join(lang, "appendix-a-glossary.md"), "w", encoding="utf-8") as fh:
            fh.write(glossary(lang))
        with open(os.path.join(lang, "WRITING.md"), "w", encoding="utf-8") as fh:
            fh.write(writing(lang))
        with open(os.path.join(lang, "_sidebar.md"), "w", encoding="utf-8") as fh:
            fh.write(sidebar(lang))
        print("%s: %d chapters + glossary + style guide" % (lang, len(BOOK)))

if __name__ == "__main__":
    main()