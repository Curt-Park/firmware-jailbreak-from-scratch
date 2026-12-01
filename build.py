#!/usr/bin/env python3
"""
build.py — regenerate the bilingual stubs and sidebars for Jailbreak From Scratch.

The book has two parallel trees that must stay in lockstep:
    en/  ch00-01-what-is-jailbreak.md ...
    ko/  ch00-01-what-is-jailbreak.md ...

Titles and section lists live here, once per language, keyed by filename.
Run this after changing the table of contents; it rewrites every stub and
both sidebars.

    python3 build.py
"""
import json
import os

EN = {
"ch00-01-what-is-jailbreak.md": ("0.1 What Jailbreaking Is", [
  "Definition — defeating code signing, isolation and verification to run unsigned code",
  "Neighbouring ideas: rooting, custom firmware, homebrew, unlocking, region-free",
  "What jailbreaking is <b>not</b>: a settings change, an account takeover, a server compromise",
  "Who does it and why: owner rights, research, preservation, accessibility, repair",
  "Tethered / untethered, per-session / persistent",
  "Map of this book: which chapter covers which layer",
]),
"ch00-02-trust-chain.md": ("0.2 The Trust Chain and Layers of Defence", [
  "The boot chain: immutable ROM → bootloader → kernel → userland",
  "Signing and verification: hashes, public keys, certificate chains, rollback prevention",
  "Runtime defences: W^X, ASLR, stack protection, hypervisor, IOMMU",
  "Isolation: processes, sandbox profiles, jails, containers",
  "Attack-surface map — break this layer and you gain that",
  "The defender's cost curve: why no layer is ever perfectly closed",
]),
"ch00-03-scope-law-ethics.md": ("0.3 Scope, Law, and Ethics", [
  "General principles for research on hardware you own",
  "Law and contract are different — warranty and terms of service vs. criminal law",
  "How to reason about jurisdictional differences (this book is not legal advice)",
  "Responsible disclosure: coordination, CVE, embargo",
  "The boundary at other people's devices, accounts and services",
  "What this book deliberately leaves out",
]),
"ch01-01-privilege.md": ("1.1 Privilege Levels and Address Spaces", [
  "Privilege levels: rings 0–3, ARM exception levels EL0–EL3",
  "MMU and page tables: the four-level walk, large pages",
  "TLB and caches: why ordering matters",
  "Kernel/user separation, SMAP and SMEP",
  "The direct map — the kernel's second window onto physical memory",
  "Mistakes that come from confusing physical and virtual addresses",
]),
"ch01-02-os-internals.md": ("1.2 OS Internals: Processes, Credentials, Isolation", [
  "Processes and threads; what actually lives in a PCB/TCB",
  "Credentials: uid/gid, tokens, capabilities, privilege bits",
  "Isolation units: chroot, jail, namespace, sandbox profile",
  "Syscall entry and return; where arguments are validated",
  "File descriptors and the lifetime of kernel objects",
  "Synchronisation, and the places races are born",
]),
"ch01-03-binary-formats.md": ("1.3 Binary Formats and Code Signing", [
  "What ELF / Mach-O / PE have in common",
  "Relocations, GOT/PLT, dynamic linking",
  "The general model of a code-signing container",
  "Encrypted firmware packages and update files",
  "What the loader verifies, and what it does not",
  "Load base and offsets: the relationship between a module and its RVAs",
]),
"ch01-04-reverse-engineering.md": ("1.4 Reading Assembly and Reverse Engineering", [
  "x86-64 and ARM64 calling conventions",
  "Stack frames, prologues and epilogues, where locals land",
  "How compiler optimisation makes code hard to recognise",
  "Ghidra / IDA / Binary Ninja workflows",
  "Symbol recovery and signature matching",
  "Patch diffing: reading intent out of a fixed binary",
]),
"ch02-01-vulnerability-classes.md": ("2.1 A Taxonomy of Vulnerabilities", [
  "Memory safety: OOB, UAF, double free, type confusion",
  "Integer problems: overflow, truncation, signedness",
  "Uninitialised memory",
  "Logic flaws: missing authentication or authorisation checks",
  "Races and TOCTOU",
  "Reference counting and object lifetime",
]),
"ch02-02-attack-surface.md": ("2.2 Enumerating the Attack Surface", [
  "Parsers: files, images, compression, network protocols",
  "IPC and brokers — where trust boundaries most often leak",
  "ioctl and driver interfaces",
  "Web content: JS engines and DOM bindings",
  "Boot, update and recovery paths",
  "Building a surface map: reachability × privilege × input control",
]),
"ch02-03-fuzzing-diffing.md": ("2.3 Fuzzing and Patch Diffing", [
  "Coverage-guided fuzzing: AFL++, libFuzzer, honggfuzz",
  "Harness design — what exactly is the input",
  "Crash triage and deduplication",
  "Patch diffing: recovering trigger conditions from a fix",
  "Regression-test corpora as a public asset",
  "The realistic limits of symbolic execution",
]),
"ch02-04-crash-to-primitive.md": ("2.4 From Crash to Primitive", [
  "Crash classes: read / write / execute",
  "Judging controllability — which value is the attacker's",
  "Reproducibility and determinism: handling probabilistic bugs",
  "Principle: a crash proves a missing patch, not exploitability",
  "The primitive ladder: leak → arbitrary read → arbitrary write → control",
  "A diagnostic order for when you are stuck",
]),
"ch03-01-heap.md": ("3.1 Heap Structure and Shaping", [
  "Allocator structure: size classes, bins, slabs, free lists",
  "Fragmentation and reuse in practice",
  "Spray techniques and the memory budget",
  "What sharing a size class really means",
  "Isolated allocators (IsoHeap and friends) and how they are worked around",
  "Typical symptoms of a failed shape",
]),
"ch03-02-uaf-alias.md": ("3.2 UAF → Alias → Type Confusion", [
  "The conditions under which a reference outlives its object",
  "Reclaim strategies and timing",
  "Same-type versus cross-type reallocation",
  "Promoting an alias into a read/write primitive",
  "Structure mapping: finding which property sits at which offset",
  "What to do when the alias only exposes logical values",
]),
"ch03-03-info-leak.md": ("3.3 Information Leaks and Defeating ASLR", [
  "Ways to read a pointer as a number",
  "The signature of a pointer interpreted as a double (denormals)",
  "Deriving heap, module and kernel bases",
  "Partial overwrites and probabilistic bypass",
  "Leak channels: timing, error messages, strings, side effects",
  "Alternatives when the leak is closed",
]),
"ch03-04-control-flow.md": ("3.4 Control-Flow Hijack and the Defences Against It", [
  "Stack-based and heap-based control-flow hijack",
  "ROP / JOP / SROP",
  "Gadget discovery and chain construction",
  "CFI, PAC, CET — what each blocks and what it does not",
  "Data-oriented attacks in outline",
  "How a disabled JIT changes the whole strategy",
]),
"ch03-05-sandbox-escape.md": ("3.5 Sandbox Escape Patterns", [
  "The broker / IPC trust boundary",
  "The surface exposed by a privileged process",
  "Bridges into the kernel: syscalls, ioctls, shared memory",
  "Routes through the filesystem and through services",
  "Common mistakes in isolation configuration",
  "What escaping buys you, and what constraints remain",
]),
"ch04-01-kernel-basics.md": ("4.1 Kernel Exploitation Basics", [
  "Kernel address space and the direct map",
  "Routes to kread/kwrite",
  "A procedure for finding structure offsets",
  "KASLR and recovering the kernel base",
  "Kernel heap constraints: why spraying is harder here",
  "Experimenting where a mistake is a panic",
]),
"ch04-02-privilege-escalation.md": ("4.2 Privilege Escalation in Practice", [
  "The general model of a credential structure",
  "Leaving the jail: what has to change for the walls to drop",
  "Security flags and policy hooks",
  "What defeating signature verification actually means",
  "The minimum-change principle: designing out side effects",
  "Verification: proving the escalation really took effect",
]),
"ch04-03-payload.md": ("4.3 Payload Delivery and Persistence", [
  "In-memory execution versus writing to disk",
  "Loaders and execute permission",
  "The price of persistence: recoverability, detectability, risk",
  "Designing automatic re-application at boot",
  "Distribution format and transport",
]),
"ch04-04-post-exploitation.md": ("4.4 Post-Exploitation Tooling", [
  "Debug servers and memory editors",
  "Tracing and instrumentation: kernel logs, hooking",
  "Patch management: original-byte checks, ordering, rollback",
  "Automation and its safety rails",
  "Signals that a tool has stopped working",
]),
"ch05-01-lab.md": ("5.1 Building a Lab", [
  "Choosing hardware and isolating it physically",
  "The limits of VMs and emulators, and their correct use",
  "Snapshots and recovery procedures",
  "Network isolation and a host server",
  "A log and evidence collection pipeline",
]),
"ch05-02-evidence.md": ("5.2 Reproducibility and Evidence", [
  "Offset tables and verification flags",
  "A format for experiment records",
  "Distinguishing 'inconclusive' from 'failed'",
  "Using regression tests to prevent regressions",
  "Retaining evidence and documenting reproduction",
]),
"ch05-03-chain-integration.md": ("5.3 Chain Integration", [
  "Designing the interface between stages",
  "Diagnosing failure: which stage died",
  "Version coupling and compatibility",
  "The tethered/persistent trade-off",
  "Turning a partial success into an asset",
]),
"ch06-01-bootloader.md": ("6.1 Bootloaders and Secure Boot Bypass", [
  "The general flow of secure boot",
  "Classic signing-bypass mistakes",
  "Recovery modes and downgrade paths",
  "Rollback prevention and key retirement",
  "Vendor-neutral case patterns",
]),
"ch06-02-browser.md": ("6.2 Browser Engine Exploitation", [
  "Engine structure and process isolation",
  "How the presence or absence of a JIT changes strategy",
  "The renderer → broker → kernel chain",
  "The cumulative effect of mitigations",
  "Design lessons from public cases",
]),
"ch06-03-kernel-uaf.md": ("6.3 From Kernel UAF to Root", [
  "Designing the race and widening the window",
  "Shaping the kernel heap",
  "Connecting to privilege escalation",
  "Stabilisation and retry strategy",
  "Analysing failure",
]),
"appendix-a-glossary.md": ("A. Glossary", [
  "ASLR, KASLR, W^X, SMEP/SMAP, PAC, CFI",
  "UAF, OOB, TOCTOU, type confusion",
  "prison, jail, sandbox, namespace",
  "kread/kwrite, direct map, page table",
  "tethered, untethered, payload, loader",
]),
"appendix-b-toolchain.md": ("B. Tools and Environment", [
  "Debuggers: gdb, lldb, kernel debugging",
  "Reverse engineering: Ghidra, IDA, Binary Ninja",
  "Fuzzing: AFL++, libFuzzer, honggfuzz",
  "Emulation: QEMU, Unicorn",
  "Exploit development: pwntools, ROPgadget",
  "Building: cross toolchains, buildroot",
]),
"appendix-c-reading.md": ("C. Further Reading", [
  "Books: OS internals, compilers, exploitation",
  "Papers: heap shaping, JIT attacks, CFI",
  "Blogs: Project Zero and research-team write-ups",
  "Public corpora: regression tests, fuzzing corpora",
  "Courses and conference talks",
]),
"appendix-d-exercises.md": ("D. Exercise Index", [
  "Exercises by chapter, with difficulty",
  "Prerequisites for each",
  "Estimated time",
  "Gate criteria",
  "A recommended order",
]),
}

KO = {
"ch00-01-what-is-jailbreak.md": ("0.1 탈옥이란 무엇인가", [
  "정의 — 서명되지 않은 코드를 실행하기 위해 서명·격리·검증을 우회하는 일",
  "인접 개념과의 구분: 루팅, 커스텀 펌웨어, 홈브루, 언락, 리전프리",
  "탈옥이 <b>아닌</b> 것: 설정 변경, 계정 탈취, 서버 침해",
  "누가 왜 하는가: 소유자 권리, 연구, 보존, 접근성, 수리",
  "테더드 / 언테더드, 세션성 / 영구성",
  "이 책의 지도: 어느 장이 어느 계층을 다루는가",
]),
"ch00-02-trust-chain.md": ("0.2 신뢰 사슬과 방어 계층", [
  "부팅 사슬: 불변 ROM → 부트로더 → 커널 → 유저랜드",
  "서명과 검증: 해시, 공개키, 인증서 체인, 롤백 방지",
  "런타임 방어: W^X, ASLR, 스택 보호, 하이퍼바이저, IOMMU",
  "격리: 프로세스, 샌드박스 프로필, 감옥(jail), 컨테이너",
  "공격면 지도 — 어느 계층을 깨면 무엇을 얻는가",
  "방어 비용 곡선: 왜 모든 계층을 완벽히 막기 어려운가",
]),
"ch00-03-scope-law-ethics.md": ("0.3 범위·법·윤리", [
  "소유한 기기에 대한 연구의 일반 원칙",
  "법과 계약은 다르다 — 보증·약관과 형법의 구분",
  "지역별 차이를 다루는 방법 (이 책은 법률 자문이 아니다)",
  "책임 있는 공개: 조정, CVE, 임바고",
  "타인 기기·계정·서비스에 대한 경계",
  "이 책이 의도적으로 다루지 않는 것",
]),
"ch01-01-privilege.md": ("1.1 권한 수준과 주소 공간", [
  "특권 수준: 링 0–3, ARM 예외 수준 EL0–EL3",
  "MMU와 페이지 테이블: 4단계 워크, 큰 페이지",
  "TLB와 캐시: 왜 순서가 중요한가",
  "커널/유저 분리와 SMAP·SMEP",
  "직접 매핑(direct map) — 커널이 물리 메모리를 보는 두 번째 창",
  "물리 주소와 가상 주소의 혼동이 만드는 실수",
]),
"ch01-02-os-internals.md": ("1.2 운영체제 내부: 프로세스·자격·격리", [
  "프로세스와 스레드, PCB/TCB에 무엇이 들어 있나",
  "자격 증명: uid/gid, 토큰, capability, 권한 비트",
  "격리 단위: chroot, jail, namespace, 샌드박스 프로필",
  "syscall 진입과 반환, 인자 검증 지점",
  "파일 디스크립터와 커널 객체의 수명",
  "동기화와 레이스가 생기는 자리",
]),
"ch01-03-binary-formats.md": ("1.3 바이너리 형식과 서명", [
  "ELF / Mach-O / PE의 공통 구조",
  "재배치, GOT/PLT, 동적 링킹",
  "코드 서명 컨테이너의 일반 모델",
  "암호화된 펌웨어 패키지와 업데이트 파일",
  "로더가 검증하는 것과 검증하지 않는 것",
  "로드 베이스와 오프셋(RVA)의 관계",
]),
"ch01-04-reverse-engineering.md": ("1.4 어셈블리 읽기와 리버싱", [
  "x86-64와 ARM64 호출 규약",
  "스택 프레임, 프롤로그/에필로그, 지역 변수 배치",
  "컴파일러 최적화가 코드를 알아보기 어렵게 만드는 방식",
  "Ghidra / IDA / Binary Ninja 워크플로",
  "심볼 복구와 시그니처 매칭",
  "패치 디핑: 수정된 바이너리에서 의도를 읽는 법",
]),
"ch02-01-vulnerability-classes.md": ("2.1 취약점 분류", [
  "메모리 안전: OOB, UAF, double free, type confusion",
  "정수 문제: 오버플로, 잘림, 부호 혼동",
  "초기화되지 않은 메모리",
  "논리 결함: 인증·권한 검사 누락",
  "레이스와 TOCTOU",
  "참조 카운트와 객체 수명",
]),
"ch02-02-attack-surface.md": ("2.2 공격 표면 열거", [
  "파서: 파일, 이미지, 압축, 네트워크 프로토콜",
  "IPC와 브로커 — 신뢰 경계가 가장 자주 새는 곳",
  "ioctl과 드라이버 인터페이스",
  "웹 콘텐츠: JS 엔진과 DOM 바인딩",
  "부팅·업데이트·복구 경로",
  "표면 지도 작성: 도달 가능성 × 권한 × 입력 통제",
]),
"ch02-03-fuzzing-diffing.md": ("2.3 퍼징과 패치 디핑", [
  "커버리지 기반 퍼징: AFL++, libFuzzer, honggfuzz",
  "하네스 설계 — 무엇을 입력으로 줄 것인가",
  "크래시 트리아지와 중복 제거",
  "패치 디핑: 수정 커밋에서 트리거 조건 역추적",
  "회귀 테스트 코퍼스라는 공개 자산",
  "심볼릭 실행의 현실적 한계",
]),
"ch02-04-crash-to-primitive.md": ("2.4 크래시에서 프리미티브로", [
  "크래시 유형: read / write / execute",
  "통제 가능성 판정 — 무엇이 공격자 값인가",
  "재현성과 결정성: 확률적 버그 다루기",
  "원칙: 크래시는 미패치의 증거일 뿐, 익스플로잇이 아니다",
  "프리미티브 사다리: leak → 임의 읽기 → 임의 쓰기 → 제어",
  "막혔을 때의 진단 순서",
]),
"ch03-01-heap.md": ("3.1 힙 구조와 셰이핑", [
  "할당자 구조: size class, bin, slab, free list",
  "단편화와 재사용의 실제 동작",
  "스프레이 기법과 메모리 예산",
  "같은 크기 클래스가 갖는 의미",
  "격리 할당자(IsoHeap 등)와 그 우회",
  "셰이핑 실패의 전형적 증상",
]),
"ch03-02-uaf-alias.md": ("3.2 UAF → 별칭 → 타입 혼동", [
  "해제 후 참조가 유지되는 조건",
  "재할당(reclaim) 전략과 타이밍",
  "same-type 대 cross-type 재할당",
  "별칭을 읽기/쓰기 프리미티브로 승격",
  "구조 매핑: 어느 속성이 어느 오프셋인지 찾기",
  "별칭이 논리값만 노출할 때의 다음 수",
]),
"ch03-03-info-leak.md": ("3.3 정보 유출과 ASLR 무력화", [
  "포인터를 숫자로 읽는 여러 방법",
  "포인터를 double로 해석했을 때의 서명(denormal)",
  "힙·모듈·커널 베이스 계산",
  "부분 덮어쓰기와 확률적 우회",
  "유출 채널: 타이밍, 오류 메시지, 문자열, 부수 효과",
  "유출이 막혔을 때의 대안",
]),
"ch03-04-control-flow.md": ("3.4 제어 흐름 탈취와 방어기법", [
  "스택 기반과 힙 기반 제어 탈취",
  "ROP / JOP / SROP",
  "가젯 탐색과 체인 구성",
  "CFI, PAC, CET — 무엇을 막고 무엇을 못 막나",
  "데이터 지향 공격(DPA) 개요",
  "JIT가 꺼져 있을 때 전략이 바뀌는 방식",
]),
"ch03-05-sandbox-escape.md": ("3.5 샌드박스 탈출 패턴", [
  "브로커 / IPC의 신뢰 경계",
  "권한 있는 프로세스가 노출하는 표면",
  "커널로 가는 다리: syscall, ioctl, 공유 메모리",
  "파일시스템과 서비스를 경유하는 경로",
  "격리 설정의 흔한 실수 패턴",
  "탈출 후 얻는 것과 남은 제약",
]),
"ch04-01-kernel-basics.md": ("4.1 커널 익스플로잇 기초", [
  "커널 주소 공간과 직접 매핑",
  "kread/kwrite를 얻는 여러 경로",
  "구조체 오프셋을 찾는 절차",
  "KASLR과 커널 베이스 복원",
  "커널 힙의 제약: 스프레이가 어려운 이유",
  "크래시가 곧 패닉인 환경에서의 실험법",
]),
"ch04-02-privilege-escalation.md": ("4.2 권한 상승의 실제", [
  "자격 구조체의 일반 모델",
  "감옥/격리 해제: 무엇을 바꾸면 풀리는가",
  "보안 플래그와 정책 훅",
  "서명 검증 무력화가 의미하는 것",
  "최소 변경 원칙 — 부작용을 줄이는 설계",
  "검증: 상승이 실제로 적용됐는지 확인하는 방법",
]),
"ch04-03-payload.md": ("4.3 페이로드 전달과 지속성", [
  "메모리 내 실행 vs 디스크 기록",
  "로더와 실행 권한",
  "지속성의 대가: 복구 가능성, 탐지, 위험",
  "부팅 시 자동 적용의 설계",
  "배포 형식과 전송 프로토콜",
]),
"ch04-04-post-exploitation.md": ("4.4 사후 도구", [
  "디버그 서버와 메모리 편집기",
  "추적과 계측: 커널 로그, 후킹",
  "패치 관리: 원본 검증, 순서, 롤백",
  "자동화와 안전장치",
  "도구가 실패할 때의 신호",
]),
"ch05-01-lab.md": ("5.1 실험실 만들기", [
  "하드웨어 선택과 물리적 격리",
  "VM·에뮬레이터의 한계와 올바른 용도",
  "스냅샷과 복구 절차",
  "네트워크 격리와 호스트 서버",
  "로그·증거 수집 파이프라인",
]),
"ch05-02-evidence.md": ("5.2 재현성과 증거", [
  "오프셋 테이블과 검증 플래그",
  "실험 기록 형식",
  "‘판별 불가’와 ‘실패’를 구분하기",
  "회귀 테스트로 회귀 막기",
  "증거 보관과 재현 절차 문서화",
]),
"ch05-03-chain-integration.md": ("5.3 체인 통합", [
  "단계 간 인터페이스 설계",
  "실패 지점 진단: 어느 단계가 죽었는가",
  "버전 결합과 호환성 관리",
  "테더드/영구 트레이드오프",
  "부분 성공을 자산으로 남기기",
]),
"ch06-01-bootloader.md": ("6.1 부트로더와 안전 부팅 우회", [
  "안전 부팅의 일반 흐름",
  "서명 우회의 고전적 실수들",
  "복구 모드·다운그레이드 경로",
  "롤백 방지와 키 폐기",
  "벤더 중립적 사례 패턴",
]),
"ch06-02-browser.md": ("6.2 브라우저 엔진 익스플로잇", [
  "엔진 구조와 프로세스 격리",
  "JIT 유무가 전략을 바꾸는 방식",
  "렌더러 → 브로커 → 커널로 이어지는 사슬",
  "완화기법의 누적 효과",
  "공개 사례에서 배우는 설계 교훈",
]),
"ch06-03-kernel-uaf.md": ("6.3 커널 UAF에서 루트까지", [
  "레이스 설계와 창 넓히기",
  "커널 힙 셰이핑",
  "자격 상승으로 연결",
  "안정화와 재시도 전략",
  "실패 분석",
]),
"appendix-a-glossary.md": ("A. 용어집", [
  "ASLR, KASLR, W^X, SMEP/SMAP, PAC, CFI",
  "UAF, OOB, TOCTOU, type confusion",
  "prison, jail, sandbox, namespace",
  "kread/kwrite, direct map, page table",
  "테더드, 언테더드, 페이로드, 로더",
]),
"appendix-b-toolchain.md": ("B. 도구와 환경", [
  "디버거: gdb, lldb, 커널 디버깅",
  "리버싱: Ghidra, IDA, Binary Ninja",
  "퍼징: AFL++, libFuzzer, honggfuzz",
  "에뮬레이션: QEMU, Unicorn",
  "익스플로잇 작성: pwntools, ROPgadget",
  "빌드: 크로스 툴체인, buildroot",
]),
"appendix-c-reading.md": ("C. 읽을거리", [
  "책: OS 내부, 컴파일러, 익스플로잇",
  "논문: 힙 셰이핑, JIT 공격, CFI",
  "블로그: 프로젝트 제로, 연구팀 writeup",
  "공개 코퍼스: 회귀 테스트, 퍼징 코퍼스",
  "강의와 컨퍼런스 영상",
]),
"appendix-d-exercises.md": ("D. 실습 색인", [
  "장별 실습 목록과 난이도",
  "필요한 선수 지식",
  "예상 소요 시간",
  "검문소(gate) 기준",
  "권장 진행 순서",
]),
}

ORDER = [
 ("ch00-01-what-is-jailbreak.md", "0 · Orientation", "0 · 오리엔테이션"),
 ("ch00-02-trust-chain.md", None, None),
 ("ch00-03-scope-law-ethics.md", None, None),
 ("ch01-01-privilege.md", "I · Foundations", "I · 기초"),
 ("ch01-02-os-internals.md", None, None),
 ("ch01-03-binary-formats.md", None, None),
 ("ch01-04-reverse-engineering.md", None, None),
 ("ch02-01-vulnerability-classes.md", "II · Finding Bugs", "II · 버그 찾기"),
 ("ch02-02-attack-surface.md", None, None),
 ("ch02-03-fuzzing-diffing.md", None, None),
 ("ch02-04-crash-to-primitive.md", None, None),
 ("ch03-01-heap.md", "III · Exploitation Primitives", "III · 익스플로잇 프리미티브"),
 ("ch03-02-uaf-alias.md", None, None),
 ("ch03-03-info-leak.md", None, None),
 ("ch03-04-control-flow.md", None, None),
 ("ch03-05-sandbox-escape.md", None, None),
 ("ch04-01-kernel-basics.md", "IV · The Kernel", "IV · 커널"),
 ("ch04-02-privilege-escalation.md", None, None),
 ("ch04-03-payload.md", None, None),
 ("ch04-04-post-exploitation.md", None, None),
 ("ch05-01-lab.md", "V · Practice", "V · 실전"),
 ("ch05-02-evidence.md", None, None),
 ("ch05-03-chain-integration.md", None, None),
 ("ch06-01-bootloader.md", "VI · Case Studies", "VI · 사례 연구"),
 ("ch06-02-browser.md", None, None),
 ("ch06-03-kernel-uaf.md", None, None),
 ("appendix-a-glossary.md", "Appendices", "부록"),
 ("appendix-b-toolchain.md", None, None),
 ("appendix-c-reading.md", None, None),
 ("appendix-d-exercises.md", None, None),
]

STUB = {
 "en": """# {title}

> **Status**: draft pending — only the table of contents is settled.

## What this chapter covers

{sections}

## Prerequisites

{prereq}

## Gate

By the end of this chapter you should be able to answer:

{gate}
""",
 "ko": """# {title}

> **상태**: 초안 예정 — 목차만 확정된 상태입니다.

## 이 장에서 다루는 것

{sections}

## 선수 지식

{prereq}

## 검문소

이 장을 마치면 아래에 답할 수 있어야 합니다.

{gate}
""",
}

PREREQ = {
 "en": {
  "ch00": "None — this is where the book starts",
  "ch01": "Chapter 0. C and pointers; basic assembly",
  "ch02": "Chapter 1. Hands-on debugger experience",
  "ch03": "Chapters 1–2. How a heap and memory layout work",
  "ch04": "Chapters 1–3. Page tables and the privilege model",
  "ch05": "Chapters 2–4. At least one exploitation primitive",
  "ch06": "Chapters 1–5 in full",
  "appendix": "None — reference material",
 },
 "ko": {
  "ch00": "없음 (책의 시작점)",
  "ch01": "0장. C 언어와 포인터, 기초 어셈블리",
  "ch02": "1장. 디버거 사용 경험",
  "ch03": "1–2장. 힙과 메모리 배치 이해",
  "ch04": "1–3장. 페이지 테이블과 권한 모델",
  "ch05": "2–4장. 최소 한 개의 익스플로잇 프리미티브",
  "ch06": "1–5장 전체",
  "appendix": "해당 없음 (참조용)",
 },
}

GATE = {
 "en": ("- Explain this chapter's core idea <b>in your own words</b>, in three sentences.\n"
        "- Reproduce the exercise, and if it failed, explain <b>why</b> it failed."),
 "ko": ("- 이 장의 핵심 개념을 <b>자기 말로</b> 3문장으로 설명할 수 있다.\n"
        "- 주어진 실습을 재현하고, 실패했다면 <b>왜 실패했는지</b> 설명할 수 있다."),
}

HEAD = {"en": "Jailbreak From Scratch", "ko": "Jailbreak From Scratch"}
HOME = {"en": "Introduction", "ko": "들어가며"}


def stub(lang, fname):
    title, secs = (EN if lang == "en" else KO)[fname]
    return STUB[lang].format(
        title=title,
        sections="\n".join("- " + s for s in secs),
        prereq=PREREQ[lang][fname.split("-")[0]],
        gate=GATE[lang],
    )


SWITCHER = ('<div class="lang">'
            '<a id="lang-en" href="#/en/README.md">English</a>'
            '<a id="lang-ko" href="#/ko/README.md">한국어</a>'
            '</div>')


def sidebar(lang):
    out = [SWITCHER, "", "- [%s](README.md)" % HOME[lang], ""]
    for fname, en_part, ko_part in ORDER:
        part = en_part if lang == "en" else ko_part
        if part:
            out.append("")
            out.append('<span class="part">%s</span>' % part)
            out.append("")
        title = (EN if lang == "en" else KO)[fname][0]
        out.append("- [%s](%s)" % (title, fname))
    out.append("")
    return "\n".join(out)


def main():
    for lang in ("en", "ko"):
        os.makedirs(lang, exist_ok=True)
        for fname, _, _ in ORDER:
            with open(os.path.join(lang, fname), "w", encoding="utf-8") as fh:
                fh.write(stub(lang, fname))
        with open(os.path.join(lang, "_sidebar.md"), "w", encoding="utf-8") as fh:
            fh.write(sidebar(lang))
        print("wrote", lang, len(ORDER), "chapters")


if __name__ == "__main__":
    main()
