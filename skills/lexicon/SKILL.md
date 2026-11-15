---
name: lexicon
description: Read and maintain the global vocabulary at ~/.claude/lexicon/terms.csv. Use when the lexicon hook names a registered word in the prompt, when a word's meaning gets agreed in conversation, when the user and you turn out to mean different things by a word, when a domain-specific term you do not know comes up, or when the user runs /lexicon to list, edit or delete entries.
---

# lexicon

A vocabulary shared by the user and the AI across every project. One row is one
meaning of one word in one domain.

## The database

`~/.claude/lexicon/terms.csv`. If it is absent, create it with the header line.

| Column | Content |
| --- | --- |
| `term` | The word |
| `domain` | A field (`開発`, `音楽`) or a project name (`archivist`) |
| `definition` | One sentence |
| `aliases` | Other spellings or translations, `;`-separated |
| `source` | `YYYY-MM-DD <project>` for a conversation, or a URL, or a file path |
| `sources` | Count of independent sources using the word in this meaning in this domain. `0` = coined |
| `created` | `YYYY-MM-DD` |
| `updated` | `YYYY-MM-DD` |

The key is `(term, domain)`. Read and write with a CSV parser (Python `csv`), never
by hand-splitting on commas.

## Reading

When the hook names words, read their rows before answering. Pick the row whose
`domain` matches the current conversation. If none matches, say which meaning you
assumed.

## What to register

Technical terms, and expressions whose meaning is fixed only inside a domain
(in `開発`, `push` means `git push`). Register one when its meaning is agreed or
adopted in conversation, including when a mismatch of meaning is found.

Not every noun. A word used in its ordinary sense is not in scope.

`domain`: a project name when the meaning holds only in that project, otherwise
the field.

## Writing

Write without asking. After writing, report it in one line.

| State | Action |
| --- | --- |
| `(term, domain)` absent | Add a row. `created` = `updated` = today |
| `(term, domain)` present | Rewrite the row. Set `updated`. Keep `created` |
| The word is another spelling of an existing row | Add it to that row's `aliases` |

Measure `sources` with [LOOKUP.md](LOOKUP.md) when a row is created and when its
`definition` changes.

**Never delete a row** outside an explicit `/lexicon` instruction.

Write `definition` in the language of the conversation.

## Words you do not know

Follow [LOOKUP.md](LOOKUP.md). Register the result only once the conversation
adopts it.

## /lexicon

| Invocation | Action |
| --- | --- |
| `/lexicon` | Show all rows as a table |
| `/lexicon <word or domain>` | Show the rows whose `term`, `aliases` or `domain` match |
| An edit or delete instruction | Apply it. Deletion happens only here |
