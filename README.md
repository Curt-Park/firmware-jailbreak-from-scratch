# Jailbreak From Scratch

> A textbook on devices, operating systems, and the chain of trust

Read the textbook in [English](en/README.md) or [한국어](ko/README.md).

**Site**: https://curt-park.github.io/jailbreak-from-scratch/

## What this book covers

This book explains how a device blocks unsigned code and where that defense fails.

It targets no specific vendor. It teaches six layers: boot, kernel, isolation, application, offense, and defense.

## Scope

1. Run every exercise only on hardware that you own or have permission to test.
2. This book gives no legal advice. Chapter 0.3 states general principles.
3. This book omits exploit procedures for specific products.

## Chapter structure

Every chapter uses five blocks:

- **Status**: how much prose exists.
- **Purpose**: one sentence stating the goal.
- **What this chapter covers**: short statements of scope.
- **Before you read**: links to prerequisite chapters.
- **Gate**: verifiable items to confirm mastery.

Read the [style guide](en/WRITING.md) before you write prose.

## Labs

Four interactive labs run in the browser with no install: [labs/](labs/index.html).

## Repository layout

```
index.html   Docsify config, language bootstrap, chapter-preserving switcher
build.py     single source of truth and automated STE linter (--check)
en/  ko/     parallel trees with identical filenames
```

```bash
python3 build.py --check        # regenerate both trees and run linter
python3 -m http.server 8080     # local preview
```

## Contribution

Open an issue for errors. Open a pull request for expansions.

The most useful report states: "this explanation did not work for me."

---

# Jailbreak From Scratch (한국어)

> 기기와 운영체제, 신뢰 사슬을 다루는 교과서

특정 벤더를 겨냥하지 않는다. 부팅, 커널, 격리, 응용, 공격, 방어 여섯 계층을 다룬다.

1. 모든 실습은 소유했거나 시험 허가를 받은 기기에서만 수행한다.
2. 이 책은 법률 자문을 제공하지 않는다. 0.3장이 일반 원칙을 다룬다.
3. 이 책은 특정 제품의 익스플로잇 절차를 다루지 않는다.

설치 없이 브라우저에서 도는 실습 네 개가 있다: [labs/](labs/index.html).

`python3 build.py --check`를 실행하면 영문과 한국어 트리를 함께 생성하고 문체 및 링크 검사를 수행한다.
