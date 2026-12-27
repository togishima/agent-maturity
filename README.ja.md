# agent-maturity

[English](README.md)

AIエージェントの使い方を業務別に振り返り、手戻り・時間・品質を改善する実験を1件提案します。独自の7段階モデルで、人や製品の格付けには使いません。

例えば、定期監視からAIが自分で障害を選び、手順を決めて修正し、検証済みPRを2回独立して作成すれば、両方が承認待ちでもLv6反復です。改善ルールを記憶しただけではLv7になりません。

## インストール

Git と POSIX シェルを使用します。取得に成功したら、同じシェルで対象の手順を選んでください。既存の同名ディレクトリがあるとコピーは停止します。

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
/agent-maturity 以下の架空記録だけで診断して。昨日、AIが指示どおりテストを1回実行した。
```

### [Codex](https://learn.chatgpt.com/docs/build-skills)

```sh
base="$HOME/.agents/skills"
mkdir -p "$base" &&
mkdir "$base/agent-maturity" &&
cp skills/agent-maturity/SKILL.md "$base/agent-maturity/"
```

```text
$agent-maturity 以下の架空記録だけで診断して。昨日、AIが指示どおりテストを1回実行した。
```

新しいセッションで上の例を実行します。期待値はLv3単発、反復未確認です。

## 判定と検証

既定は直近30日、業務別に最新10実行まで。同じ実行は重複排除し、2件以上を反復、Lv7では改善サイクルを単位とします。証拠不足は未確認です。許可された資料だけを使い、機密は事前に除いてください。読み取り専用の指示に強制力はありません。

[判定基準](skills/agent-maturity/SKILL.md) ・ [架空ケース](tests/cases.psv) ・ [MIT](LICENSE)

静的な構成確認は python3 tests/check.py で行います。モデル評価では各行の第2列のみを上の例の記録と置き換えてください。第3列の反復最高値 / 最高到達点（? は未確認）と照合し、根拠、6軸、実験1件も確認します。
