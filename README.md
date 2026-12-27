# agent-maturity

[日本語](README.ja.md)

Assess how AI agents work in each workflow and choose one experiment to improve rework, time or quality. This original seven-level model evaluates operations. Never use it to rank people or products.

For example, on two scheduled scans a single agent independently selects a fault, plans a fix, implements it and verifies a PR each time. That supports repeated Lv6 even with both PRs awaiting approval. Saving a lesson alone cannot establish Lv7.

## Install

Use Git and a POSIX shell. After a successful checkout, choose a client below in the same shell. An existing destination directory stops the copy.

```sh
git clone --depth 1 --branch v0.1.0 https://github.com/togishima/agent-maturity.git &&
cd agent-maturity
```

### [Claude Code](https://code.claude.com/docs/en/skills)

```sh
base="$HOME/.claude/skills"
mkdir -p "$base" &&
mkdir "$base/agent-maturity" &&
cp skills/agent-maturity/SKILL.md "$base/agent-maturity/"
```

```text
/agent-maturity Assess only this fictional record. Yesterday AI ran tests once exactly as directed.
```

### [Codex](https://learn.chatgpt.com/docs/build-skills)

```sh
base="$HOME/.agents/skills"
mkdir -p "$base" &&
mkdir "$base/agent-maturity" &&
cp skills/agent-maturity/SKILL.md "$base/agent-maturity/"
```

```text
$agent-maturity Assess only this fictional record. Yesterday AI ran tests once exactly as directed.
```

Try the example in a fresh session. Expect one Lv3 run and no confirmed repetition.

## Assessment and checks

Defaults cover the last 30 days and up to ten recent independent runs per workflow. Two qualifying instances establish repetition. Lv7 counts improvement cycles. Missing evidence stays unknown. Supply only authorized, redacted material. Read-only instructions cannot enforce permissions.

[Rubric](skills/agent-maturity/SKILL.md) · [Synthetic cases](tests/cases.psv) · [MIT](LICENSE)

Run python3 tests/check.py for static structure checks only. For model evaluation replace the example record with column two of each case in a fresh session. Compare with column three (highest repeated / peak, ? means unknown). Inspect evidence, six axes and one experiment too.
