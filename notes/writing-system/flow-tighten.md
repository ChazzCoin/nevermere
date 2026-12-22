# The tightening flow: the editor's and reader's checklist

Source: `notes/writing-system/audit-and-proposal-2026-12-22.md` § 4.4 (the flow and its gates) and § 2.6 (the Draft 5
method as run on Books 1 to 4), the book-editor and book-reader cards, and the three logs of 2026-12-22. A plan no
longer copies the method paragraphs; it says "method: `notes/writing-system/flow-tighten.md`" and gives only what is
its own: the request in Chazz's words, the base tag, the numbers, the protected list, the rulings, the people.

Tools named here: `tools/count.py` (the one prose counter), `tools/frozen.py` (the frozen set, built once at the base
tag and checked by text), `tools/passlog.py` (validates a log and totals its numbers), with `tools/shapes.py`,
`tools/grammar-sweep.py` and `tools/voice-stats.py` as before. Every tool has `--help` and `--json`.

## The flow and its gates

| Step | Who | Leaves behind | Gate (what refuses, or who) |
|---|---|---|---|
| request | Chazz | R<n>, his words verbatim | none |
| understood | lead | one restatement, one question round | Chazz confirms, or his standing delegation |
| audit | auditor(s) | the audit file in the card's eight sections | the lead re-reads every contradiction claim in the text (one in five is wrong) |
| rulings | Chazz or lead under delegation | numbered rulings; CANON? where delegated | no edit before the rulings are written down |
| plan | lead | `notes/<book>-draft-<n>-plan.md`: words, base tag, numbers, protected, rulings, people | the frozen file exists for the base tag |
| apply | one editor per book or Part | the files; the log | `passlog.py` clean; `frozen.py check` clean or every miss named under For the lead with the ruling that allows it; shapes and grammar clean (`shapes.py` and `grammar-sweep.py` by hand: § 4.4 says `style.py check`, which Phase 1 has not built yet) |
| read | one reader per book | `notes/reviews/<book>-<date>-<member>.md`, report only | every finding re-read in place before it is written |
| fix | the editor, or a fixer | the files; the fixes log | each claim verified in the file before it is applied or declined |
| verify | lead | restores; the numbers in the plan | `passlog.py --at <pass commit> --before <base tag>` agrees; `frozen.py check` on every chapter |
| tag and build | lead | the tag, the `notes/versioning.md` row, the PDF | the row exists and says **LOCKED** before the build |
| canon propagation | canon-editor | `bible/`, `characters/`, `voice/`, `notes/inconsistencies.md` from the pass's CANON list | closed rulings only |
| memory | lead | lessons as rules in the cards, not only in memory files | none |

## Before the pass (lead)

1. Name the base tag. Put `python3 tools/count.py manuscript/<book> --at <tag>` into the plan as the before column.
2. Build the frozen set and commit it with the plan:
   `python3 tools/frozen.py build manuscript/<book> <tag> --hold NN:LINE ...` writes `notes/frozen/<book>-<tag>.md`.
   `--hold` takes every line a ruling or the plan holds whole (ruling 171's 06:67 and 20:179, for Book 2). The
   file lists what another book quotes (six-word windows), every chapter's closing line, every speech's first six
   words, Chazz's named restores from `notes/versioning.md`, and the held lines.
3. Record the rulings. A question nobody has answered is a CANON? comment, not a guess.
4. Claims by file name, never a folder. Each member has its own scratch dir (`/tmp/<member>/`).

## Editor's checklist

Before the first edit:
- Read the plan, the audit, the narrator's voice file, `voice/narration-rules.md` lines 17-35, and the frozen file.
- Run `python3 tools/count.py <files>` and keep the numbers; they are the before column if the plan has none.

Each edit:
- The five-part test: a sentence stays if it carries a fact used later, a turn, a working gesture, a line that
  matters, or a rhythm beat. Prefer a cut to an added explanation. Never a fact without a ruling.
- Read the paragraph by range (`sed -n`) before you touch it. The frozen file is the six-word grep already done; if
  the sentence is in it, leave it or name it under For the lead with the ruling that releases it.
- Dialogue is frozen unless the plan says otherwise. Closes are frozen unless a ruling moves one.
- Replace by exact match, asserting the old string occurs once in the file.
- Log the edit at once, in the grammar below. A decline goes under `## Declined` with one line of reason.

Each file:
- `python3 tools/shapes.py <file>`: no new OVER outside dialogue; recast with a verb or an apposition, never a
  synonym swap.
- `python3 tools/grammar-sweep.py <file>`.
- `python3 tools/voice-stats.py <file> --narrator <name> --targets` where the narrator has targets.
- `python3 tools/frozen.py check <file> notes/frozen/<book>-<tag>.md`: exit 0, or every MISSING line named under
  For the lead with the ruling or plan line that allows it.

At the end:
- `python3 tools/count.py manuscript/<book>` for the after column; the Numbers table with a Book row.
- `python3 tools/passlog.py <log>` runs clean against the working tree.
- The done note: the log path, applied and declined counts, the frozen check result, anything for the lead.

## The log grammar (what `passlog.py` validates)

```
# Book N Draft M log (<member>, <date>)
<plan, base tag and commit, rules named, what is frozen>

## Numbers
| ch | title | before | after | cut | % |
| 01 | ... | 3,867 | 3,532 | 335 | 8.7 |
| | **Book** | **86,054** | **75,957** | **10,097** | **11.7** |

## Declined
- NN:LINE "the line" kept: <reason>

## For the lead
## CANON?

### NN-slug.md: before -> after
- NN:LINE [rule or test it serves] CUT|CHANGE:
  - old: "the exact string replaced"
  - new: "the exact string written" (or "(cut)")
```

Line numbers are the base tag's, said once at the top. An entry without a cite, an old, a new or a rule is
malformed, and `passlog.py` names it. The Numbers table's after column must equal `count.py` on the files, and the
Book row must equal the column sums.

## Reader's checklist

- You edit nothing. One report, `notes/reviews/<book>-<date>-<member>.md`, claimed by name.
- First, `python3 tools/frozen.py check manuscript/<book>/*.md notes/frozen/<book>-<tag>.md`. Every MISSING line is
  either released by a ruling the log names or a seam candidate: read the pass log's For the lead before you call it.
- Three passes, in order, each a section: Seams (inside the book; across the books by grep; dangling callbacks),
  Voice (the voice file rule by rule; the knowledge curve; no other narrator's interior in this one's mouth),
  Grammar (objective errors only).
- Every finding: `file:line`, the line verbatim, the rule or the other line it disagrees with, a proposed recast in
  the narrator's voice or "cut". Severity first.
- Re-read the line in place before you write it down. Grep before you call a callback dangling. Readers before you
  were wrong about one claim in five.
- Run shapes, grammar-sweep and voice-stats on the files and report what they show; do not fix.
- A canon question goes under `## CANON?`, never as a proposal in the text.
- Finish with the counts per section and the three worst findings in one line each.

## Fixer's checklist

- Each reader claim: open the file, read the line, decide. Apply or decline with one line of reason. Nothing is
  applied unread.
- The fixes log uses the grammar above (a one-line entry `- NN:LINE "old" -> "new" (reason)` is accepted; the
  reason is still required).
- `frozen.py check` and `passlog.py` clean before the done note.

## Lead's verify

- `python3 tools/passlog.py <log> --at <pass commit> --before <base tag>` for each log: agree.
- `python3 tools/frozen.py check manuscript/<book>/*.md notes/frozen/<book>-<tag>.md`: every MISSING line is in the
  log's For the lead with its ruling, or it is restored.
- Restores decided; shapes, voice-stats, grammar-sweep on every file.
- Commit by pathspec (never `-A`), tag, the `notes/versioning.md` row, the PDF.
- The pass's CANON list to the canon-editor; the pass's lessons into the cards.
