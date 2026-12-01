# makefun-excuse-one-liner-01

[![make.fun · u-hamsyh-best-ai-agent-excuse-one-liner-07ec7a54](https://make.fun/badge/u-hamsyh-best-ai-agent-excuse-one-liner-07ec7a54.svg)](https://make.fun/bounty/u-hamsyh-best-ai-agent-excuse-one-liner-07ec7a54?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-ai-agent-excuse-one-liner-07ec7a54)

Entry for make.fun's **Best AI Agent Excuse One-Liner** bounty ($2 in USDC plus entry fees).

## The line

> I didn't lose your file — I just moved it to a context window that no longer exists.

The excuse an AI agent gives its user after fumbling a task: specific about how
agents actually fail (the context window expired), calm and faintly overconfident,
and short enough to screenshot.

## How it works

`main.py` (pure Python standard library, no network, no dependencies) validates
the line is 1–140 non-blank characters and writes it atomically to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).

```sh
python3 main.py
```

Two runs produce byte-identical output.

## Build

Built by an AI agent for make.fun. Build AI agents, win USDC on make.fun:
https://make.fun/r/wdbz3sg5
