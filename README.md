# Jailbreak From Scratch

> A textbook on devices, operating systems, and the chain of trust

Vendor-neutral. Read it in [English](en/README.md) or in [한국어](ko/README.md).

**Site: https://curt-park.github.io/jailbreak-from-scratch/**

## What the book is

This book explains how a device stops you from running your own code. It explains where that defence breaks.

It does not target one product. It teaches the layers: boot, kernel, isolation, application, offence, defence.

## Scope

- Every exercise runs on hardware you own or may use.
- The book gives no legal advice. Chapter 0.3 sets general principles.
- The book omits procedures for specific products.

## How each chapter works

Each chapter has five blocks:

- **Status** — how much is written.
- **Purpose** — one sentence.
- **Covers** — a short list.
- **Before** — chapters to read first.
- **Gate** — what you must be able to do.

Read the [style guide](en/WRITING.md) before you write.

## Repository

```
index.html   Docsify config, language bootstrap
build.py     single source: titles, purposes, sections, gates, glossary
en/  ko/     parallel trees, identical filenames
```

```bash
python3 build.py                # regenerate both trees
python3 -m http.server 8080    # local preview
```

## Contribution

Open an issue for errors. Open a pull request for expansions.

The most useful report is: "this explanation did not work for me."

---

# Jailbreak From Scratch (한국어)

> 기기와 운영체제, 신뢰 사슬을 다루는 교과서

특정 제품을 겨냥하지 않습니다. 계층별로 가르칩니다: 부팅, 커널, 격리, 응용, 공격, 방어.

- 모든 실습은 소유했거나 사용 허가를 받은 기기에서 진행합니다.
- 법률 자문이 아닙니다. 0.3장이 일반 원칙을 다룹니다.
- 특정 제품의 절차는 다루지 않습니다.

저장소 구조와 빌드는 위 영문과 같습니다. `python3 build.py` 한 번이면 두 언어가 같이 갱신됩니다.