# lexicon

AI との会話で使う単語帳。語の取得・追加・編集を会話の背後で行う。影響範囲はスキルのインストール先で決まる。

```
発言 ─▶ hooks/match.py ─(一致)─▶ SKILL.md ─▶ <X>/.claude/lexicon/terms.csv
                                    │
                                    └─(知らない語)─▶ LOOKUP.md ─▶ Web
```

| ファイル | 役割 |
| --- | --- |
| [skills/lexicon/SKILL.md](skills/lexicon/SKILL.md) | 取得・追加・編集・一覧（`/lexicon`） |
| [skills/lexicon/LOOKUP.md](skills/lexicon/LOOKUP.md) | 調べ方。差し替えはこのファイルだけ |
| [skills/lexicon/hooks/match.py](skills/lexicon/hooks/match.py) | 発言と `term`/`aliases` を照合し、スキルを促す。会話ログのパスを `source` 用に渡す |

## 影響範囲

| インストール先 `<X>/.claude/skills/lexicon/` | CSV | 範囲 |
| --- | --- | --- |
| `X = ~`（ルート） | `~/.claude/lexicon/terms.csv` | 全プロジェクト |
| `X = <repo>` | `<repo>/.claude/lexicon/terms.csv` | その repo のみ |

CSV はスキルの外に置く。スキルを差し替えてもデータは残る。

## 導入（ルート）

1. スキルを置く。

   ```
   ln -s ~/Develop/lexicon/skills/lexicon ~/.claude/skills/lexicon
   ```

2. hook を `~/.claude/settings.json` に登録する（自動では登録しない）。

   ```json
   {
     "hooks": {
       "UserPromptSubmit": [
         {
           "hooks": [
             { "type": "command", "command": "python3 ~/.claude/skills/lexicon/hooks/match.py" }
           ]
         }
       ]
     }
   }
   ```

## 導入（repo）

1. スキルを置く。

   ```
   ln -s ~/Develop/lexicon/skills/lexicon <repo>/.claude/skills/lexicon
   ```

2. hook を `<repo>/.claude/settings.json` に登録する。

   ```json
   {
     "hooks": {
       "UserPromptSubmit": [
         {
           "hooks": [
             { "type": "command", "command": "python3 \"$CLAUDE_PROJECT_DIR\"/.claude/skills/lexicon/hooks/match.py" }
           ]
         }
       ]
     }
   }
   ```

hook は呼ばれたパス（シンボリックリンクを解決しない）から CSV を決める。`.claude/skills/lexicon/` 経由のパスで登録する。

CSV は初回の書き込み時にスキルが作る。

## 確認

```
echo '{"prompt":"push して"}' | python3 skills/lexicon/hooks/match.py
```

`push` の行が対応する CSV にあれば `additionalContext` が出力され、なければ何も出ない。
