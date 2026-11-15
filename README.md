# lexicon

AI との会話で使う、プロジェクトをまたいだ単語帳。語の取得・追加・編集を会話の背後で行う。

```
発言 ─▶ hooks/match.py ─(一致)─▶ SKILL.md ─▶ ~/.claude/lexicon/terms.csv
                                    │
                                    └─(知らない語)─▶ LOOKUP.md ─▶ Web
```

| ファイル | 役割 |
| --- | --- |
| [skills/lexicon/SKILL.md](skills/lexicon/SKILL.md) | 取得・追加・編集・一覧（`/lexicon`） |
| [skills/lexicon/LOOKUP.md](skills/lexicon/LOOKUP.md) | 調べ方。差し替えはこのファイルだけ |
| [skills/lexicon/hooks/match.py](skills/lexicon/hooks/match.py) | 発言と `term`/`aliases` を照合し、スキルを促す |

正本の CSV はスキルの外（`~/.claude/lexicon/terms.csv`）に置く。スキルを差し替えてもデータは残る。

## 導入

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

CSV は初回の書き込み時にスキルが作る。

## 確認

```
echo '{"prompt":"push して"}' | python3 skills/lexicon/hooks/match.py
```

`push` の行が CSV にあれば `additionalContext` が出力され、なければ何も出ない。
