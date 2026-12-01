# Jailbreak From Scratch

A vendor-neutral textbook on devices, operating systems, and the chain of trust.
탈옥을 처음부터 — 기기와 운영체제, 신뢰 사슬을 계층별로.
특정 기기를 겨냥하지 않는, 신뢰 사슬과 계층별 방어를 다루는 교과서입니다.

**Read it: https://curt-park.github.io/jailbreak-from-scratch/**

| | |
|---|---|
| English | [`en/`](en/README.md) |
| 한국어 | [`ko/`](ko/README.md) |

## Repository

```
index.html   Docsify config, language bootstrap, chapter-preserving switcher
build.py     single source of truth for titles and section lists (both languages)
en/  ko/     parallel trees, identical filenames
```

```bash
python3 build.py                # regenerate every stub and both sidebars
python3 -m http.server 8080     # → http://localhost:8080
```

## Scope

No jailbreak procedure or exploit code for any specific device. No content aimed at
another person's device, account, or service. Chapter 0.3 covers general legal
principles, not legal advice.

특정 기기의 탈옥 절차나 익스플로잇 코드는 다루지 않습니다. 0.3장의 내용은 일반 원칙이며
법률 자문이 아닙니다.
