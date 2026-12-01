# D. 실습 색인

> 상태: 장 표에서 생성됨.

## 목적

이 색인은 책의 모든 실습 과제를 나열한다.

## 실습

| 실습 | 장 | 보여주는 것 |
|---|---|---|
| [1.1 페이지 워크](../labs/address.html ':ignore') | 1.1 | 4단계 워크, 그리고 한 프레임으로 가는 두 경로 |
| [1.2 프로세스와 감옥](../labs/process.html ':ignore') | 1.2 | 자격과 감옥 루트를 바꾸고 둘 다 확인한다 |
| [1.3 오프셋에서 주소로](../labs/rva.html ':ignore') | 1.3 | 베이스 더하기 RVA, 그리고 베이스 변경 |
| [1.4 함수 읽기](../labs/assembly.html ':ignore') | 1.4 | 두 분기를 추적하고 결정 명령을 말한다 |
| [1.5 브레이크포인트](../labs/debugger.html ':ignore') | 1.5 | 명령 앞에서 멈추고, 스텝하고, 레지스터 비교 |
| [2.2 표면 순위](../labs/surface.html ':ignore') | 2.2 | 권한과 도달성으로 정렬한다 |
| [2.3 커버리지 퍼징](../labs/fuzzing.html ':ignore') | 2.3 | 경로가 발견되며 코퍼스가 커지는 과정 |
| [2.4 크래시 분류](../labs/crash.html ':ignore') | 2.4 | 읽기, 쓰기, 실행 오류를 비교한다 |
| [2.5 디버그 포트](../labs/hardware.html ':ignore') | 2.5 | 부트 로그를 캡처하고 플래시를 덤프한다 |
| [3.1 힙 재사용](../labs/heap.html ':ignore') | 3.1, 3.2 | 슬롯 해제, 재할당, 낡은 핸들로 읽기 |
| [3.3 포인터 찾기](../labs/leak.html ':ignore') | 3.3 | denormal을 찾아 원시 주소를 알아낸다 |
| [3.4 ROP 체인](../labs/rop.html ':ignore') | 3.4 | 가젯 세 개를 하나의 메모리 쓰기로 엮는다 |
| [4.1 커널 오프셋](../labs/offsets.html ':ignore') | 4.1 | 오프셋을 찾고 각각을 검증한다 |
| [4.2 권한 상승](../labs/credentials.html ':ignore') | 4.2 | 필드 세 개 변경, syscall로 확인 |
| [4.3 페이로드 전달](../labs/payload.html ':ignore') | 4.3 | 네 검사를 순서대로 통과한다 |
| [4.4 패치와 롤백](../labs/rollback.html ':ignore') | 4.4 | 점프보다 케이브, 역순으로 복원 |
| [5.1 실험실 준비](../labs/labsetup.html ':ignore') | 5.1 | 복원, 재부팅, 덤프를 파괴 단계 전에 확인한다 |
| [5.2 오프셋 기록](../labs/evidence.html ':ignore') | 5.2 | 다섯 열이 오프셋을 측정으로 만든다 |
| [5.3 체인 통합](../labs/chain.html ':ignore') | 5.3 | 태그 로그로 실패 단계를 찾는다 |
| [6.2 프로세스 경계](../labs/browser.html ':ignore') | 6.2 | 렌더러, 브로커, 커널과 각 단계의 조건 |
| [6.3 레이스 창](../labs/race.html ':ignore') | 6.3 | 검사와 사용 사이의 틈을 넓힌다 |

## 장별 검문소

| 장 | 실습 | 검문 항목 |
|---|---|---|
| [0.1 탈옥이란 무엇인가](ch00-01-what-is-jailbreak.md) |  | 3 |
| [0.2 신뢰 사슬과 방어 계층](ch00-02-trust-chain.md) |  | 3 |
| [0.3 범위, 법, 윤리](ch00-03-scope-law-ethics.md) |  | 3 |
| [1.1 권한 수준과 주소 공간](ch01-01-privilege.md) | 있음 | 3 |
| [1.2 프로세스, 자격, 격리](ch01-02-os-internals.md) | 있음 | 3 |
| [1.3 바이너리 형식과 코드 서명](ch01-03-binary-formats.md) | 있음 | 3 |
| [1.4 어셈블리를 읽는 법](ch01-04-reverse-engineering.md) | 있음 | 3 |
| [1.5 동적 디버깅과 런타임 관찰](ch01-05-dynamic-debugging.md) | 있음 | 4 |
| [2.1 취약점의 분류](ch02-01-vulnerability-classes.md) |  | 3 |
| [2.2 공격 표면을 그리는 법](ch02-02-attack-surface.md) | 있음 | 3 |
| [2.3 퍼징과 패치 디핑](ch02-03-fuzzing-diffing.md) | 있음 | 3 |
| [2.4 크래시에서 프리미티브까지](ch02-04-crash-to-primitive.md) | 있음 | 3 |
| [2.5 하드웨어·물리 공격 표면](ch02-05-hardware-physical-surface.md) | 있음 | 4 |
| [3.1 힙 배치와 셰이핑](ch03-01-heap.md) | 있음 | 3 |
| [3.2 use-after-free에서 타입 혼동까지](ch03-02-uaf-alias.md) |  | 3 |
| [3.3 정보 유출과 ASLR 무력화](ch03-03-info-leak.md) | 있음 | 3 |
| [3.4 제어 흐름 탈취와 방어](ch03-04-control-flow.md) | 있음 | 3 |
| [3.5 샌드박스를 탈출하는 법](ch03-05-sandbox-escape.md) |  | 3 |
| [4.1 커널 익스플로잇 기초](ch04-01-kernel-basics.md) | 있음 | 3 |
| [4.2 권한을 상승시키는 법](ch04-02-privilege-escalation.md) | 있음 | 3 |
| [4.3 페이로드 전달과 지속성](ch04-03-payload.md) | 있음 | 3 |
| [4.4 탈옥 후의 도구](ch04-04-post-exploitation.md) | 있음 | 3 |
| [5.1 실험실을 만드는 법](ch05-01-lab.md) | 있음 | 3 |
| [5.2 재현성과 증거](ch05-02-evidence.md) | 있음 | 3 |
| [5.3 체인 통합](ch05-03-chain-integration.md) | 있음 | 3 |
| [6.1 부트로더와 안전 부팅 우회](ch06-01-bootloader.md) |  | 3 |
| [6.2 브라우저 엔진 익스플로잇](ch06-02-browser.md) | 있음 | 3 |
| [6.3 커널 use-after-free에서 루트까지](ch06-03-kernel-uaf.md) | 있음 | 3 |

각 검문소가 그 장이 요구하는 과제를 나열한다. 장을 열어 읽는다.
