# The Nevermere working system: audit and proposal (process-architect, 2026-12-22)

Item #14 (R4) on crew continue-nevermere. Chazz's words: "hire on someone to audit everything weve done and find
skills/flows/rasa brain structure that we can build out to make writing and creating stories like we have been doing
far more efficient and seamless + professional. Like extracting the different writing styles into their own roles or
styles concept."

Method: every file named in the process-architect card read by range (`head`, `sed -n`), the crew board and files,
the member cards, the rulings file, the memory index and the method memories, and `git show --stat 9cfcd41`. Every
claim below cites a path; where I did not find a thing, I say so. Nothing outside this file was edited. Counts are
`wc -w` on text after `<!-- -->` comments and `#` lines are stripped unless a cited log gives its own number.

---

## 1. Inventory

| Layer | What exists | Where | State (checked) |
|---|---|---|---|
| Canon: world | 16 bible files (premise, world, factions, mythology, melancholia, eta, objects, captive-mind, book-of-alignment, 22-travelers, alignment, coherence, macro, jump-speech, glossary, alignment-framework/) | `bible/` (`ls`) | Live. `bible/glossary.md` still carries 7 template markers from the kit (`grep -c '<'`); the glossary is not the spelling authority the kit intended |
| Canon: people | 21 files incl. `_index.md`, `_template.md`, `supporting.md` | `characters/` | Live; `_template.md` is kit scaffold, unused as a form |
| Canon: structure | Part outlines + week spines for Book 1; `book-2-entropy/`, `book-3-silence/` (overview, 3 movement spines, open-questions); `book-4-eternal/` (treatment, drafting-brief, overview); `the-fairway/` (treatment, chapter-spine, draft plans, timeline); `the-fall-of-melancholia/` stub; `series-isolation.md` (walls + blend points for five volumes) | `plot/` | Live. `plot/spine.md`, `structure.md`, `beats.md` are kit files (9cfcd41) sitting beside the project's own outline |
| Manuscript | Book 1: 65 scene files in three Part folders (21+22+22 md incl. gitkeep/README); Book 2: 21 ch; Book 3: 21 ch; Book 4: 21 ch; Fairway: 11 ch | `manuscript/*/` | Prose words now: B1 ~109.4k (36.5k+34.8k+38.1k), B2 76.0k, B3 57.6k, B4 55.7k, Fairway 36.0k (my wc; editors' logs give 75,957 / 57,482 / 55,706: `notes/book-2-draft-3-log.md`, `-3-draft-3-log.md`, `-4-draft-2-log.md`) |
| Voice: rules | `narration-rules.md` (LOCKED, 4 working rules + establishing shots 5-7), `register-arc.md` (Lamar/Sophie by week + Naming Lamar), `sentence-shapes.md` (13 capped shapes, swaps rule), `literary-review.md` (5-pass template + deliverable form) | `voice/` | Live and binding (`voice/narration-rules.md:3-4`, `voice/sentence-shapes.md:11-13`) |
| Voice: narrators | `lamar-voice.md` (150 lines, 14 checkable rules, keep-verbatim list), `sophie-voice.md` (159; 16 rules; keep-verbatim by Draft 1 line numbers), `hark-voice.md` (142; rules as bullets; header-comment shape), `hannah-voice.md` (185; 14 rules; benchmark inside the file; Draft 4.2 and 4.6 addenda) | `voice/` | Live. Only Clay has a file under `voice/benchmarks/` (`clay-brun.md`, 226 lines, two registers); `_template.md` is the kit form |
| Voice: templates | `pov.md`, `style-guide.md` | `voice/` | **Unfilled kit templates** (`voice/pov.md:14-20`, `voice/style-guide.md:24-30` still `<placeholders>`); the episode-drafter card tells drafters to read them (`~/.galt/crew/drafts/members/episode-drafter.md:17-18`) |
| Voice: experiments | `hannah-anachronisms.md`, `lamar-gatsby-sample.md` | `voice/experiments/` | Reference |
| Tools: prose | `shapes.py` (42 lines, caps lint, counts swaps), `prose-stats.py` (44, review numbers), `voice-stats.py` (128, per-narrator targets hard-coded as Python lambdas; `--narrator lamar\|sophie\|hannah\|hark`, Lamar default, no Clay), `grammar-sweep.py` (43, mechanical errors), `hannah-list.py`, `hannah-split.py` (Hannah-only helpers), `wip-text.py` (changed-scene text delivery since tag) | `tools/` | All argv-parsed by hand (no argparse); docstrings present |
| Tools: build | `pdf/build-book.py` (designed 6x9 PDF; PLATES table hard-coded for books 1-3 AND overridable by `NEVERMERE_MANIFEST`; gallery; version from `git describe`), `pdf/build-text-only.py`, `pdf/assets-book{1,2,3,4}.py`, `pdf/assets-fairway.py` (plate + gallery manifests with absolute paths into `~/Desktop/Nevermere/Official`), `pdf/book.css`; `media/render-image.py`, `edit-image*.py`, `letter-cover.py`, `render-audio*.py` | `tools/pdf/`, `tools/media/` | Live. Two sources of truth for plates (`build-book.py:43-87` vs `assets-book1.py`) |
| Process: plans | 7 plan files: B1 Draft 2, 3, 4, 5; B2 Draft 2; B3 Draft 2; Fairway belles (unapplied) | `notes/*-plan.md` | Each opens with Chazz's words verbatim, then method, numbers, change log |
| Process: logs | B1 D4: ledger/seams/grammar per Part + fold-map + scene-index; B1 D5: log, pass2, fixes per Part + 5.1 logs (R2, R3); B2 D3 (2,690 lines), B3 D3 (1,512), B4 D2 (1,224); Fairway 4.x: applied-A/B, 4-1, 4-2, 4-4 A/B/C, 4-6 voice + grammar, 4-8, seams, geography audit; canon sweeps 12-21, 12-22 | `notes/` | Every edit logged `file:line`, old, new, rule (e.g. `notes/book-2-draft-3-log.md:1-8`) |
| Process: audits | 9 audits (B2 review + pass, B3 review + pass, character description, continuity+restraint, backstory fit, original characters, B1 audit for D5) | `notes/audits/` | The B1 audit is the model the book-auditor card points at (`book-auditor.md:9-10`) |
| Process: versioning | `notes/versioning.md`: scheme, the loop (wip text → official → lock → bump), build command, History table (22 tags) | `notes/versioning.md` | Hand-maintained table; the build reads git, not the table |
| Process: rulings | 173 rulings in one file **outside the repo**, in a previous crew's folder | `/Users/chazzromeo/rAI/galt-crews/voice-pass-and-entropy/files/R1-rulings.md` (797 lines, 59 headings) | Lead-written; Chazz's rulings and the lead's under delegation mixed; CANON? ones flagged in the heading |
| Process: inconsistencies | 2,457 lines; Closed by date (04-26, 05-04, 05-07, 08-24, 12-10, 12-22), Open, topic sections | `notes/inconsistencies.md` | Prose entries; the canon-editor card makes every ruling a Closed entry here (`canon-editor.md:20-22`) |
| Process: ledgers | 8 master ledgers (26,308 lines; `knowledge.md` 6,268), 21 episode sheets, 21 B2 chapter sheets, 21 B3 chapter sheets | `ledgers/` | Kit forms, filled (decisions.md has 117 dated entries). Pre-Draft-4 line cites are pointers (`notes/book-one-draft-4-fold-map.md:3-6`). No B4 or Fairway sheets found |
| Briefs | 7 applier/revision briefs | `notes/briefs/` | The Book 2 Draft 2 brief is the template for "benchmark then appliers" (`notes/briefs/2026-12-19-book-2-draft-2-brief.md`) |
| Crew cards | 15 draft member cards: episode-drafter, entropy-drafter, silence-drafter, spine-builder, continuity-keeper, story-editor, voice-reviser, shape-reviser, book-auditor, book-editor, book-reader, canon-editor, process-architect (+ video-editor, domain-proverbs, unrelated) | `~/.galt/crew/drafts/members/` | All layer `draft`; none promoted. Standards file in the worktree: `.galt/crew/standards.md` (14 lines) |
| Crew boards | continue-nevermere (17 items, 10 members, `files/` R1-R3), voice-pass-and-entropy (rulings), finish-the-full-rough-a124 (render scripts, covers, plates cache under `files/`) | `/Users/chazzromeo/rAI/galt-crews/*/` | `build-book.py:5` defaults `NEVERMERE_FILES` to the old crew's `files/` |
| Memory | ~50 memory files + `MEMORY.md` index (methods, crew lessons, visual) | `~/.claude/projects/-Users-chazzromeo--ai-router-user-repos-585bd9ed45-Nevermere/memory/` | The only place the process lessons are written down as rules |
| Skills | `/literary-review` | `.claude/skills/literary-review/` per memory `literary-review-skill.md` | **Not found in this worktree**: `.claude/` holds only `scratch/` (`ls -la .claude`); `.claude/` is gitignored (`.gitignore:28`) |
| The kit | rasa.domain.writer 0.3.1, commit 9cfcd41 (2026-06-08): 21 files (voice templates, 8 ledgers, setting/, glossary, plot spine/structure/beats, character template, MEMORY.md, memory/) | `git show --stat 9cfcd41` | The templates reference 9 skills (`/draft-scene` ×7, `/voice-check`, `/scene-state`, `/knowledge-update`, `/negative-space-update`, `/location-card`, `/foreshadow-trace`, `/character-card`, `/beat-out`) and 6 rules + 3 agents (`continuity-discipline.md`, `voice-fidelity.md`, `style-guide-enforcement.md`, `pov-discipline.md`, `period-fidelity.md`, `negative-space-discipline.md`; `continuity-checker`, `period-fidelity-checker`, `negative-space-tracker`). **None of those skills, rules or agents exists in the repo**; the commit says the toolkit under `.claude/` is gitignored and reinstallable, and it is not installed here |
| Visual | `visual/register.md`, `places/` sheets (Canon / Look / Choices / Open), `characters/_index.md`, `boats.md`, `costume.md`, 105 prompts, `covers/README.md` (series logic), `people-and-places.md`, `renders/`, `plates/` | `visual/` | Live; a Choice becomes canon only when Chazz confirms (`visual/README.md:19-21`) |

What this says in one line: the project built its own working system on top of a kit whose automation never arrived.
The rules live in prose (voice files, cards, memory); the checks live in seven small scripts; the state lives in
hand-kept tables; and the lessons live in one person's memory folder.

---

## 2. The workflows as actually run

### 2.1 Drafting an episode (Book 1) or a chapter (Books 2-4, Fairway)

Reconstructed from `episode-drafter.md`, `entropy-drafter.md`, `silence-drafter.md`, `story-editor.md`,
`continuity-keeper.md`, `plot/book-4-eternal/drafting-brief.md`, and the rulings file §§ 280-490.

1. **Spine first.** spine-builder writes the week spine (Book 1) or movement spine (Books 2-3) to the resolution of
   `plot/part-1-week-spine.md` (`spine-builder.md:9-16`). Book 4 skipped spines: one treatment + one drafting brief
   with canon cites per chapter (`plot/book-4-eternal/drafting-brief.md:7-16`).
2. **Read list, in order.** The card fixes the order: CLAUDE.md, the benchmark, previous episode's prose, the ledgers,
   the day's spine, character files, bible by grep, period, Closed inconsistencies, the rulings file end to end
   (`episode-drafter.md:16-29`). Book 2-3 drafters add "the Book 1 pages your chapter doubles, end to end"
   (`entropy-drafter.md:22-25`).
3. **Shape rules.** One scene per file, header shape fixed, 8-10k words a day with an 11k ceiling (`episode-drafter.md:31-38`,
   `.galt/crew/standards.md:24` rule 11); Book 2 4-7k a chapter with a `<!-- dates: | doubles: -->` header
   (`manuscript/book-2-entropy/README.md:7-10`); Book 3/4 a `<!-- when: | agrees with: | proposed: -->` header
   (`voice/hark-voice.md:136-142`).
4. **Canon gaps** become `<!-- CANON? -->` on their own line and a sheet row, never a question to the lead
   (`episode-drafter.md:44-49`). Counts now: B2 84, B3 22, B4 21, B1 31, Fairway 0 (`grep -rc 'CANON?' manuscript/`).
5. **Sheet after prose:** `ledgers/episodes/s1eNN-*.md` with Scenes, end-of-day state, facts, knowledge curve, hints,
   quirks, CANON? flags, open questions (`episode-drafter.md:66-71`; example `ledgers/episodes/s1e01-dec-01.md`).
6. **Drafter checks before done:** shapes.py pasted in the sheet (ruling 119), prose-stats, grep own callbacks
   (memory `drafter-grep-own-callbacks`), re-read every cited Book 1 page for facts (memory
   `drafter-page-closed-then-fact-reread`), `done --check "<scenes and counts> · <registers> · <CANON? count> · <end state match>"`.
7. **Review:** story-editor reads against the voice file, canon, knowledge curve, period, with the literary-review
   template from ruling 122; REOPEN on hard-rule breaks, NOTE on taste (`story-editor.md:25-35, 55-61`).
8. **Fold:** continuity-keeper folds the sheet into the eight master ledgers and drift-checks against the previous
   day (`continuity-keeper.md:19-30`).
9. **Reopen → fixer** (a separate member when the drafter is on the next item) (memory `crew-fixer-pattern`).

What worked: the read order, the CANON? convention, the sheet, the benchmark-first rule for new voices (Book 2 and 3
Draft 2 and Book 4 1.0 each had the lead draft ch 1 before appliers: `notes/book-two-draft-2-plan.md:14`,
`notes/book-three-draft-2-plan.md § Method`, `plot/book-4-eternal/drafting-brief.md:10-11`).

What failed or cost time (each a memory file, all 2026-12-10 unless said):
- **Claims by folder** blocked the parallel fixer twice; became ruling 82 and standard rule 14 (`crew-claim-by-name`,
  `.galt/crew/standards.md:31`, rule 14).
- **Stale item text**: the real reopen list was in lead notes, not the item (`crew-fixer-pattern`).
- **Drafting from the spine, not the drafted prose**: Ep 21 door scene rewrote Ep 14's (`drafter-read-drafted-prose-not-spine`).
- **Callbacks from a compaction summary**: Book 2 ch 21 had seven slips grep caught and two that cost a reopen
  (`drafter-grep-own-callbacks`).
- **Page-closed drafting without the fact re-read**: Book 3 ch 19 came back with nine contradictions
  (`drafter-page-closed-then-fact-reread`).
- **Claims released mid-draft** because the board judges idleness by board activity (`crew-claims-released-midwork`);
  **`crew next` stale** (`crew-next-is-stale`); **hire without `--model`** silently used the default model
  (`crew-hire-with-model`).

### 2.2 A voice pass (Book 1, 2026-12-10) and a voice re-draft (Books 2-3 Draft 2, 2026-12-19/20)

Book 1: voice-reviser rewrote one episode per item under `voice/narration-rules.md` (Joel to target, one pause per
moment, first-appearance breakdowns, no narrating the narration) with facts frozen (`voice-reviser.md:9-18`);
story-editor's voice review ran `git diff before..after` and checked six things, Joel under 0.5/1k among them
(`story-editor.md:40-47`).

Books 2-3: a review first (`notes/audits/2026-12-19-book-2-review.md`: "is Lamar's voice her own, or does she write
like Clay"), then **checkable rules** written into the voice file with per-chapter targets
(`voice/lamar-voice.md:125-150`), targets coded into `tools/voice-stats.py`, the lead re-drafts ch 1 as the benchmark,
five appliers re-draft whole chapters with Write (not a sweep), run `voice-stats.py --targets`, commit nothing, the
lead reads, fixes and commits by path (`notes/briefs/2026-12-19-book-2-draft-2-brief.md § Method`). Numbers: mean
sentence 21.2 → 11.8, 60+ word sentences 359 → 4 (`notes/audits/2026-12-19-book-2-draft-2-pass.md`); Book 3 19.9 → 15.4
(`notes/audits/2026-12-20-book-3-draft-2-pass.md`).

What worked: the audit → checkable rules → tool → benchmark → appliers chain; "a miss marked `!` is recast, never
swapped" (`voice/lamar-voice.md:124`).
What cost: the targets exist twice (voice-file table and Python lambdas, `tools/voice-stats.py:14-40`); Hannah's
rule 10 anachronism list "to be kept in" a file (`voice/hannah-voice.md:127`) is a word list the tool does not read;
the keep-verbatim lists cite line numbers of a tagged draft that later passes moved (book-editor-3's done note asks
the lead to update `voice/sophie-voice.md:157-159`; board 06:46).

### 2.3 A shape pass (2026-12-10)

Chazz's directive and the measured rates are in `voice/sentence-shapes.md:3-7`; the caps table and "judged not
counted" rules follow. Ruling 119 made any OVER a reopen and sent a shape-reviser through every drafted chapter
(`R1-rulings.md:424-430`). The first spot check found synonym swaps; ruling 129 fixed the tool to count swaps and
case, and set "a pass may not change a sentence's subject, claim, or a ledger-pointed callback"
(`R1-rulings.md:479-483`; `voice/sentence-shapes.md:50-55`). Ruling 132 fixed the frozen set for Book 1 (dialogue,
KEEP Joel, lines Books 2-3 quote, callback payoffs) and the per-episode measure for 1,200-2,800-word scene files
(`R1-rulings.md:497-500`; memory `shape-pass-ruling-132-frozen-set`).

What worked: a tool with the rule's name in it, run by the drafter and hand-counted by the reviewer.
What cost: the pass ran on Part 2 before the ruling and left "the way" at 1.80/1k with 107 kept; the swap round
reopened four items (`shape-pass-swap-is-not-a-fix`). The frozen set was discovered by failure, not declared up front.

### 2.4 Structural tightening (Book 1 Draft 4, 2026-12-21)

Diagnosis: three line-level drafts took 5% off; the length was the four-scene-a-day quota
(`notes/book-one-draft-4-plan.md:9-19`). Flow (`:62-70`): (1) triage ledger per Part, one reader each, no prose
touched, one row per scene in a fixed format (`:72-85`); (2) lead consolidates against the target and writes
verdicts; (3) appliers per Part (cuts, folds, trims; header comments; shapes + voice-stats; grep for references to
cut events); (4) lead reads seams, checks the plate manifest, tags 4.0, re-points later-book cites by the fold map;
(5) grammar readers per Part, tag 4.1. Result 175,487 → 125,127 words, 87 → 68 scenes, 19 folds, 0 outright cuts
(`:87-93`; `notes/book-one-draft-4-fold-map.md`). Render rule from Chazz: no scene labels, a journal
(`tools/pdf/build-book.py:20-22`).

What worked: the scene rule ("knows, wants, or does"), the ledger row format, the scene index of who cites each
scene (`notes/book-one-draft-4-scene-index.md`), the fold map as the re-pointing authority.
What cost: `git add -A` by a lead swept a member's staged files into the wrong commit (memory `lead-commits-by-path`,
58f78ed; the Draft 4 memory: "a shared index swept other agents' staged deletions into my Part 2 commit"). The seam
reader found Rachel's sleepwalking gone from Part 1 and left it for the lead (`notes/book-one-draft-4-seams-part-1.md § Left for the lead`).

### 2.5 The Fairway five-part sentence pass (Draft 4.4 → 4.8, 2026-12-21)

The test: a sentence stays if it carries a fact used later, a turn, a working gesture, a line that matters, or a beat
of rhythm; else cut (`notes/book-one-draft-5-plan.md:13-14`, named "the Fairway 4.4 test"). Logs list every removed
sentence verbatim with a two-word reason (`notes/the-fairway-draft-4-4-log-A.md:3-20`: `[restates]`, `[no work]`,
`[explains]`, `[reprise]`). Then 4.5 Chazz restored two cuts; 4.6 three voice-integrity readers and three grammar
readers per chapter range, each finding verified by the lead before a script applied it
(`notes/the-fairway-draft-4-6-voice-log.md:3`, `-grammar-log.md:3`); 4.7 Chazz restored a contraction and the voice
file got an exception clause (`voice/hannah-voice.md:185`); 4.8 rulings 164/168/169 written in. Versions in
`notes/versioning.md § History` (fairway 1.0 → 3.6) and the Fairway memory for 4.x.

What worked: the test is one sentence long and transferable; "readers report, lead verifies, script applies" kept
readers out of the files; Chazz's restores were absorbed as rules (4.2 announcing rule, 4.7 exception) rather than
left as one-offs.
What cost: an editor ran `git stash` in the shared worktree (memory `the-fairway-draft-4`: "editors must not git
stash"); the 4.4 cuts produced seams the 4.6 readers then had to find (`-4-6-voice-log.md:5-7`: dangling "and that",
lost antecedents).

### 2.6 The Draft 5 method (Book 1, 2026-12-21; Books 2-4 on this crew, 2026-12-22)

The full chain, as run on Book 1 (`notes/book-one-draft-5-plan.md`, memory `book-one-draft-5`):

1. **Audit** (`notes/audits/2026-12-21-book-one-audit.md`): Numbers per Part with a proposed target; Fat by seven kinds
   with three verbatim examples each; Later canon table (present / absent / contradicted / fix); Pace levers with
   before/after; Folds; Lines that must not move; Questions only the writer can answer; per-scene appendix tables.
   Three Part auditors; "the lead verified every contradiction claim against the text; three were wrong" (`:9-13`).
2. **Rulings** on the audit's questions (163-170, `R1-rulings.md:711-772`) before any edit.
3. **Pass 1, paragraph level**, one applier per Part, every cut logged verbatim (`notes/book-one-draft-5-log-part-1.md`).
4. **Pass 2, sentence level**, three editors, protected scenes line-trimmed only, every doubtful sentence grepped
   against Books 2-4, three least-sure cuts flagged per Part; the lead restored seven (`...-pass2.md`; plan `:12-17`).
5. **Readers** (seam, voice, grammar; report only) → **fixers** verify each claim in the file and apply or decline
   with a reason (`notes/book-one-draft-5-fixes-part-1.md:3-4`: 26 applied, 3 declined, each verified).
6. **Lead**: restores, shapes + grammar-sweep, commit by pathspec, tag `book1-draft-5.0`, PDF.

On this crew the same chain ran on three books at once with new cards: book-auditor (reads; one audit file in the
card's eight sections, `book-auditor.md:12-30`), book-editor (exact-match Python replacements asserting the old string
occurs once; six-word grep across `manuscript/` before any change; dialogue frozen; log format; own `/tmp/<member>/`;
never git; `book-editor.md:11-27`), book-reader (one report in `notes/reviews/`, three passes, "readers before you
were wrong about one claim in five", `book-reader.md:11-26`), canon-editor (`canon-editor.md`). Results: B2 86,054 →
75,957, B3 64,647 → 57,482, B4 59,578 → 55,706 (board done notes; the logs' § Numbers). Each editor stopped short of
the audit's target and said why: frozen lines, closes, "the room" (board 06:37, 06:46, 06:50).

What worked: audit before plan; rulings before edits; the five-part test at paragraph then sentence scale; every edit
logged with the rule it serves (`notes/book-2-draft-3-log.md:3-8`); fixers verifying readers; the lead's restore step.
What cost (this crew, 2026-12-21/22):
- **Read-only hook**: book-auditors could not Write their deliverable or run python; audits were posted as board
  notes in parts and the lead saved them (`files/R1-book-auditor-book2.md:3-7`; manager note "option c extended").
- **Reader claims wrong one in five** (`book-reader.md:24`, `R1-plan.md:10-11`), so a verify step is mandatory and costs
  a second read of every finding.
- **Scratch-dir collisions**: two appliers shared `/tmp/d5` (memory `book-one-draft-5` § How to apply); the cards now
  say "your own scratch dir".
- **`done` refused on uncommitted claims** until `--uncommitted` was found in the refusal text, not the card
  (memory `crew-done-uncommitted-flag`).
- **Card claims too narrow for the work**: book-editor-2 and -3 needed one line each in `voice/lamar-voice.md` and
  `voice/sophie-voice.md` and were refused; left for the lead (board 06:46, 06:50).
- **Every editor wrote its own word counter** (`/tmp/book-editor-3/count.py`, `notes/book-3-draft-3-log.md:9`;
  "python, before = ..." `notes/book-4-draft-2-log.md:7`); the standard says prose = words after headers and comments
  stripped, and no tool in `tools/` does only that.
- **Line numbers drift under the editor**: every log cites the base text's line numbers (`notes/book-3-draft-3-log.md:4-6`),
  the voice files' keep-verbatim lists cite Draft 1 line numbers, and the Book 2 Draft 3 pass had to strip every
  `pN/NN:lines` cite in header comments to `pN/NN` (`notes/book-2-draft-3-log.md:10-13`).

### 2.7 Canon rulings and their propagation

The chain: Chazz says a thing in conversation → the lead writes a numbered ruling (his verbatim words when his,
"lead under Chazz's delegation, CANON? for Chazz" when not) in `R1-rulings.md` → the canon-editor records it as a
Closed entry in `notes/inconsistencies.md` and edits `bible/`, `characters/`, `plot/`, `voice/`, citing the number
(`canon-editor.md:9-22`) → the editors carry it into prose, flagged in the log as `CANON` with the ruling number
(`notes/book-one-draft-5-log-part-1.md:14-16`) → the keeper re-points ledgers (ruling 134). Unruled gaps are
`<!-- CANON? -->` in prose and `(proposed)` in voice files (`voice/lamar-voice.md:5-6`).

What worked: one number per decision; the verbatim quote at the top of every plan and voice file; CANON? as a
non-blocking flag; `notes/inconsistencies.md` Open/Closed as the index of what still needs Chazz.
What cost: the rulings file lives in another crew's folder outside the repo and git (`R1-rulings.md` path above), so
every card must give the absolute path (`book-auditor.md:22-23`); rulings and inconsistencies are prose, so "what
does ruling 167 bind" is a grep; 158 CANON? comments are open in the manuscript with no list of which are answered
(the book-2 chapter sheets count them per chapter, `ledgers/book-2/ch01-the-toast.md:4`, but no roll-up exists);
the same fact can be pinned in five places (bible, character file, voice file, header comment, plot) and the
2026-12-22 canon-edit log shows each has to be found and changed by hand (`notes/books-2-4-canon-edits-2026-12-22.md`).

### 2.8 The PDF build and versioning

`notes/versioning.md` fixes the tag scheme (`book<N>-draft-<major>.<minor>`), the loop (small plain-text deliveries
via `tools/wip-text.py` between official renders; "when Chazz says the words, cut the tag"; a tagged version is never
rebuilt), and the build command with its five env knobs (`:1-24, 39-48`). `build-book.py` stamps the imprint from
`git describe --tags --match 'book<N>-draft-*'` (`:35-37`). History is a hand table (`:50-74`).

What worked: tag → build → lock → bump; the imprint showing "working (n commits past)" so an interim PDF is visibly
interim; wip-text as the default delivery.
What cost: the plates table is in the build script for books 1-3 and in manifests for all five
(`build-book.py:43-87` vs `tools/pdf/assets-*.py`); manifests hold absolute paths into Chazz's Desktop corpus
(`assets-book1.py:7`); `NEVERMERE_FILES` defaults to a dismissed crew's folder (`build-book.py:5`); Book 1 sits near
the 7 MB outbox cap and needs hand-tuned plate pixels and JPEG quality (memory `pdf-build-and-worktree`); the version
history table is not read by anything, so the build and the table can disagree; the versioning of "which draft of
Book 1 does Book 2 Draft 3 agree with" is only in prose (`manuscript/book-2-entropy/README.md:12`).

### 2.9 Portrait and cover work

`visual/` is a visual bible with the same discipline as prose: a place sheet has Canon (cited) / Look / Choices /
Open, and a Choice is reversible until Chazz confirms (`visual/README.md:9-21`). Covers follow one series rule, camera
distance = narrator distance (`visual/covers/README.md:3-16`). Portraits are built from grepped text with cites in
the prompt (memory `portraits-from-text`); the first set built on invented Choices was overturned by the text
audit and ruling 138. Gallery back matter is driven by the `GALLERY` list in each manifest
(`build-book.py:88, 100-112`; `visual/people-and-places.md:3-8`).

What worked: Choices labelled as Choices; the audit of description before rendering; captions in the narrator's
voice; one series logic for all covers.
What cost: the render script lives in the dismissed crew's `files/` (memory `image-generation`); lettering and the
wall are known model failures handled by prompt wording (same memory); 13 faces remain Choices pending
(`visual/people-and-places.md` status column; memory `people-and-places-gallery`); cover rounds ran as many tags with
no text change (fairway 3.1, 3.2, 3.4, 3.5: `notes/versioning.md:66-70`), which the tag scheme allows but which
mixes "text version" and "cover version" in one counter.

---

## 3. The "style" concept

A **style** is one narrator's voice as a reusable unit: everything a drafter, editor or reader needs to write, cut
or judge that narrator's page, in one place, loadable by name. Today the parts exist but are scattered across the
voice file, the tool's source, the benchmark chapter, the plan files, the rulings and the isolation map.

### 3.1 What exists per narrator

| Part of a style | Clay (B1) | Lamar (B2) | Sophie (B3) | Hark (B4) | Hannah (Fairway) |
|---|---|---|---|---|---|
| Voice file | `voice/narration-rules.md` (LOCKED) + `voice/benchmarks/clay-brun.md` | `voice/lamar-voice.md` | `voice/sophie-voice.md` | `voice/hark-voice.md` | `voice/hannah-voice.md` |
| Document kind, address, frame | journal; Brother Joel = reader; Nov 2003 (`CLAUDE.md § Point of view`; `plot/series-isolation.md:11`) | confession that circles; to Clay; months after Dec 13 (`lamar-voice.md:24-33, 61-67`) | witness's account, forward; to Laurel; 2003 at the fortress (`sophie-voice.md:32-41, 72`) | builder's notebook; to the boy and the girl; 2003, last (`hark-voice.md:27-35, 77`) | narrative in dated sittings; to anyone reading; autumn 1889 (`hannah-voice.md:17-22, 53-60`) |
| Benchmark text | `voice/benchmarks/clay-brun.md` (two registers, validated by Chazz; `:22-28`) + Ep 1 sc 1 and Ep 2 as revised (`narration-rules.md:3`) | ch 01 by convention (`notes/book-two-draft-2-plan.md:14`); **no file under `voice/benchmarks/`** | ch 01 by convention (`notes/book-three-draft-2-plan.md § Method`); no benchmark file | `manuscript/book-4-eternal/01-rome.md` named WHOLE (`drafting-brief.md:10-11`); no benchmark file | `hannah-voice.md § Benchmark: the opening` ("a tuning fork, not manuscript", `:135`) |
| Checkable stats targets | **none in a tool**: Joel under 0.5/1k and prose floor 7,000 live in prose (`narration-rules.md:16-19, 41`); `voice-stats.py` has no Clay narrator | 14 rules, table in file (`lamar-voice.md:127-141`) + lambdas in `voice-stats.py:14-40` | 16 rules, table (`sophie-voice.md:137-153`) + `SOPHIE_ROWS` | bullets, not a table (`hark-voice.md:115-133`) + tool rows | 14 rules, table (`hannah-voice.md:118-131`) + tool rows; rule 10 word list not read by the tool |
| Shape caps | shared `voice/sentence-shapes.md` (series-wide) with Clay's device "put it beside" named (`:40-42`) | shared; durations and the exit not taken are hers | shared; "the one wrong thing" capped 0.2 | shared; years as digits allowed (`hark-voice.md:133`) | shared; "as if" ≤ 4 (`hannah-voice.md:130`) |
| Devices (kept on purpose) | sniffing, the forensic column, the cuss once a scene (`register-arc.md`) | durations, the exit named flatly, "You thought it was X" | the one wrong thing, "the second time of it", stop shown | principle → instance → correction, maxims capped | periodic sentence, abstraction earned, people by one thing |
| Banned: other narrators' markers | ruling 133: smelling is Clay's (`R1-rulings.md:502-504`) | rules 1-2, 5 (no filing, no smell, no Clay refusal) | rules 4-7 (no nose, no filing, no day names, no clocks) | one bullet (`hark-voice.md:130-131`) | rule 8 (`hannah-voice.md:126`) |
| Frozen set | dialogue, Joel openers (now 7 entries, r163), lines Books 2-4 quote, callback payoffs, Chazz restores (r132, `notes/book-one-draft-4-plan.md:42-52`) | § "What stays, verbatim" (`lamar-voice.md:147-150`), four real breaks by Draft 1 line | keep-verbatim list by Draft 1 line numbers (`sophie-voice.md:157-159`) | **none written** | 4.5/4.7 restores (`hannah-voice.md:166-185`) |
| Register arc | `voice/register-arc.md` (week by week, Lamar and Sophie; Naming Lamar) | not written as an arc; the circling form stands in | reveal-cadence rules (`bible/melancholia.md`, five rules; `sophie-voice.md:3-18`) | one argument per chapter (`hark-voice.md:40-43`) | parts by her age (`plot/the-fairway/overview.md`) |
| Knowledge walls | `plot/series-isolation.md` row 1 and § The walls | row 2 | row 3 | row 4 | row 5 |
| Header comment shape | Episode / Scene headers, dateline (`manuscript/part-1-whos-the-girl/05-*.md:1-7`) | `<!-- dates: | doubles: -->` (`book-2-entropy/README.md:7-9`) | `<!-- when: | agrees with: | proposed: -->` (`01-two-walls.md:1`) | same shape (`hark-voice.md:136-142`) | draft-history comment (`the-fairway/01-*.md:1`) |
| Review template | `voice/literary-review.md` (all narrators) | same, + "Book 2 review" reopen list (`story-editor.md:49-53`) | same | same | same |
| Hard rules | `CLAUDE.md § Hard rules`, `.galt/crew/standards.md` | `lamar-voice.md § Hard rules, same as Book 1` | `sophie-voice.md § Hard rules, § The frame` | `hark-voice.md § What he may not do` | `hannah-voice.md § Hard rules, § encoding rule` |

Gaps, in order of cost:
1. **Clay has no checkable rule set in a tool.** The most-revised narrator is checked by shapes, prose-stats and a
   Joel grep done by hand (`notes/audits/2026-12-21-book-one-audit.md:27-29` counts Joel, sniffs, earphones by grep).
2. **Targets are duplicated** in prose and Python for four narrators; a change to a rule is two edits and they have
   drifted once already (Hannah's rule 5 "you" floor "yields" to the 4.2 rule in prose; `hannah-voice.md:170`).
3. **Frozen sets are line-numbered to dead drafts** (Sophie: Draft 1; Lamar: "ch 08:105 ... in Draft 1"), and Hark has
   none, so every editor rebuilds the set by grep.
4. **Four of five narrators have no benchmark file**; the benchmark is "chapter 1 at HEAD", which moves.
5. **The other narrators' marker list is written five times**, slightly differently each time.

### 3.2 Proposed file shape

One folder per narrator, prose for people and one structured file for tools, both under `voice/` so nothing moves:

```
voice/
  styles/
    clay.yaml        lamar.yaml   sophie.yaml   hark.yaml   hannah.yaml
  clay-voice.md      (new: today's narration-rules + register-arc stay as they are and are pointed at)
  lamar-voice.md ... (unchanged prose)
  benchmarks/
    clay-brun.md     lamar.md   sophie.md   hark.md   hannah.md   (each: the passage, cited to file:tag, + what it captures)
  sentence-shapes.md (shared, unchanged)
  literary-review.md (shared, unchanged)
```

`voice/styles/<narrator>.yaml` (every field exists today somewhere; the file only gathers them):

```yaml
id: lamar
book: 2                       # manuscript/book-2-entropy/
narrator: Lamar Artare
document: confession that circles
address: Clay                 # "you" is always Clay
written: months after 2002-12-13
voice_file: voice/lamar-voice.md
benchmark: voice/benchmarks/lamar.md
register_arc: null            # clay: voice/register-arc.md
isolation_row: 2              # plot/series-isolation.md
header: "<!-- dates: ... | doubles: ... -->"
length: {chapter_min: 4000, chapter_max: 7000}
shapes: voice/sentence-shapes.md      # shared caps; per-narrator overrides below
shape_overrides: {"the one thing": 0}
targets:                      # the voice file's table, one row each; voice-stats reads THIS
  - {rule: 6, name: mean sentence, max: 15}
  - {rule: 6, name: sentences 60+ words, max: 2}
  - {rule: 8, name: I openers %, max: 25}
  - {rule: 11, name: quotation marks, max: 0}
  # ...
markers_banned:               # other narrators' devices, one list, generated from the other four styles' `devices`
  - {of: clay, pattern: '\b(smell|smelt|nose)\b'}
  - {of: clay, pattern: '\bcolumn\b|put (it|that) beside'}
devices:                      # hers; also what the other styles ban
  - {name: durations, pattern: '\b\w+ (minutes?|hours?|seconds?)\b', cap: null}
  - {name: the exit, pattern: '\b[Tt]he exit\b', cap: 2}
frozen:                       # text-anchored, never line-numbered
  - {kind: closing-line, scope: every chapter}
  - {kind: dialogue}
  - {kind: quoted-from, book: 1}            # found by six-word grep
  - {kind: text, quote: "You thought it was a house."}   # the Marmar paragraph etc.
  - {kind: break, quote: "..." }           # the real breaks, by their first words
hard_rules: [voice/lamar-voice.md#hard-rules, CLAUDE.md#hard-rules, .galt/crew/standards.md]
review: voice/literary-review.md
```

How each role loads it:
- **Drafter**: `python3 tools/style.py brief lamar` prints the read list in order (voice file, benchmark, isolation row,
  header shape, length band, devices, banned markers) and the first forty lines of the benchmark. The card's read
  list becomes one command and stops drifting between cards.
- **Editor**: `python3 tools/style.py check lamar <file>` runs shapes + voice-stats + grammar-sweep + frozen-set check
  against the style, prints `!` rows and any frozen line touched (diff against the base tag). One command replaces
  the three the book-editor card lists (`book-editor.md:18-20`).
- **Reader/reviewer**: `python3 tools/style.py review lamar <file>` prints the literary-review Numbers line filled in,
  and the voice rules as a checklist with counts, so the report starts from measured rows and the reader spends time
  on judgment.
- **Lead**: `style.py frozen lamar` builds the frozen set for a book at a tag (cross-book quoted lines by six-word
  grep, closing lines, dialogue, Chazz restores from `notes/versioning.md`) and writes it to a file the editors read.

Portable: the YAML shape and `style.py` are story-independent. Repo-local: every value in the five files.

---

## 4. Proposed structure: a rasa brain for the writer domain

```mermaid
flowchart LR
  subgraph canon [Canon: data]
    B[bible/ characters/ plot/]
    R[canon/rulings/*.md  numbered records]
    I[notes/inconsistencies  Open/Closed index generated]
    V[notes/versions.yaml  tag table the build reads]
    L[ledgers/  episode + chapter sheets, master ledgers]
  end
  subgraph styles [Styles]
    S[voice/styles/*.yaml + voice files + benchmarks]
  end
  subgraph tools [Tools: one package]
    T[storykit: count, shapes, stats, voice, grammar, frozen, style, log, rule, version, build, wip]
  end
  subgraph roles [Roles: member cards]
    D[drafter]:::r --> E[book-editor]:::r --> Rd[book-reader]:::r --> F[fixer]:::r
    A[book-auditor]:::r
    C[canon-editor]:::r
    K[continuity-keeper]:::r
    M[cover/portrait maker]:::r
  end
  subgraph skills [Skills: slash commands]
    K1[/draft-scene/] K2[/audit-book/] K3[/tighten/] K4[/read-book/] K5[/fix/] K6[/rule/] K7[/tag-and-build/] K8[/literary-review/]
  end
  Flow[Flow: request → audit → rulings → plan → apply → read → fix → verify → tag → build] --> roles
  roles --> skills --> tools
  tools --> styles
  tools --> canon
  classDef r fill:#eee,stroke:#333
```

### 4.1 Roles (promote these draft cards to library cards, with the lessons baked in)

| Role | From card | Bake in (each from a logged failure) |
|---|---|---|
| **drafter** (one card, parameterised by style) | `episode-drafter`, `entropy-drafter`, `silence-drafter` | `style.py brief <narrator>` as step 1; grep `manuscript/` for every place/object/door before writing (`drafter-read-drafted-prose-not-spine`); grep own callbacks and re-read every cited page for facts before done (`drafter-grep-own-callbacks`, `drafter-page-closed-then-fact-reread`); claim files by name; own scratch dir |
| **book-auditor** | `book-auditor` | writes `files/R<n>-...` (needs write to the crew files folder, not the repo: the read-only hook lesson); the eight sections become a template file the skill fills; the lead verifies every contradiction claim (B1 audit `:9-13`) |
| **book-editor** | `book-editor` + `shape-reviser` + `voice-reviser` | one card: a plan, a style, a log; `style.py check` after each file; frozen set from `style.py frozen`, not rebuilt by hand; exact-match replacement asserting once; may claim the voice file lines the plan names (the refused-claim lesson) |
| **book-reader** | `book-reader` + `story-editor` (review half) | report only; the literary-review template; the "one in five wrong" rule stays in the card until the measured rate falls |
| **fixer** | implicit today (Draft 5 fixers, week2-fixer) | verifies each reader claim in the file before applying; applied/declined with reasons (`notes/book-one-draft-5-fixes-part-1.md`); the one role allowed to touch prose after a read |
| **canon-editor** | `canon-editor` | `rule.py add` writes the record; `rule.py propagate` lists every file that mentions the old wording; Closed entry generated from the record |
| **continuity-keeper** | `continuity-keeper` | unchanged; add chapter sheets for Book 4 and the Fairway (none exist) |
| **cover/portrait maker** | none (the lead did it) | prompts from `visual/` sheets only; Choices labelled; `letter-cover.py`; outputs to `visual/renders/` and the corpus; never a tag without a text change unless the versions table has a `cover_only` flag |
| **lead** (writer flavour) | general lead + `lead.md` | the flow in § 4.4 with its gates; commit by pathspec only (`lead-commits-by-path`); `--model` on every hire; never release claims on a silent drafter without `git status` (`crew-claims-released-midwork`) |

### 4.2 Styles

§ 3.2. Five style files, five benchmark files, one shared shapes file, one shared review template.

### 4.3 Skills (slash commands; each is a thin wrapper over a role card + `style.py`)

| Skill | Does | Reads | Writes | Gate |
|---|---|---|---|---|
| `/draft-scene <style> <spine ref>` | the drafter card as a procedure: brief, read list, draft, self-checks, sheet | style, spine, previous prose, ledgers | one prose file + one sheet | shapes clean; CANON? listed; end-state match stated |
| `/audit-book <book>` | the B1 audit's eight sections, numbers filled by tools | manuscript, style, rulings, inconsistencies Open | `notes/audits/<date>-<book>-audit.md` | every contradiction claim has both `file:line`s |
| `/tighten <book> <plan>` | the five-part pass (paragraph then sentence) with the log format | plan, style, frozen set | prose + `notes/<book>-draft-<n>-log.md` | no frozen line touched (tool-checked); `!` rows recast; log validates |
| `/read-book <book>` | seam, voice, grammar report | style, prose, cross-book grep | `notes/reviews/<book>-<date>.md` | every finding verbatim with `file:line` |
| `/fix <report>` | verify each finding in place; apply or decline | report, prose | prose + fixes log | each finding marked verified |
| `/rule <text>` | number, record, Closed entry, propagation list | rulings folder | `canon/rulings/NNN.md`, inconsistencies entry | a quote of Chazz's words or "lead under delegation, CANON?" |
| `/tag-and-build <book>` | versions table row, tag, PDF or wip text, size check | versions.yaml, manifest | tag, PDF, table row | tag after last commit; imprint equals row; size under 7 MB |
| `/literary-review <file>` | exists in memory; reinstall tracked | style, file | review note | per `voice/literary-review.md` |

### 4.4 Flow: request to tag, with gates

```
R<n> request (Chazz's words verbatim)
  → understood (lead restates; one question round)                    gate: Chazz confirms or standing delegation
  → audit  (/audit-book or a lead audit file)                          gate: lead verifies contradiction claims
  → rulings (/rule for each question; CANON? where delegated)          gate: rulings recorded before any edit
  → plan   (notes/<book>-draft-<n>-plan.md: Chazz's words, method, numbers, protected, process)
  → apply  (/tighten or /draft-scene; one editor per book or Part)     gate: style.py check clean; log validates; frozen untouched
  → read   (/read-book; report only)
  → fix    (/fix; verify then apply)                                   gate: each claim verified
  → verify (lead: log vs files, restores, shapes/voice/grammar)        gate: numbers in the plan
  → tag-and-build (/tag-and-build)                                     gate: versions row; LOCKED
  → canon propagation (canon-editor from the pass's CANON list)
  → memory (lessons as rules into cards, not only memory files)
```

Every gate is a thing a tool can refuse, except the first and the lead's verify.

### 4.5 Data

| Record | Today | Proposed | Why |
|---|---|---|---|
| Rulings | one 797-line prose file outside the repo | `canon/rulings/NNN-<slug>.md` in the repo with frontmatter (`n`, `date`, `by: chazz\|lead`, `status: canon\|canon?`, `binds: [paths]`, `quote`) and a generated `canon/rulings/INDEX.md` | grep-able, git-tracked, "what does 167 bind" is a field; cards stop carrying an absolute path |
| Inconsistencies | 2,457-line prose file | keep the prose; generate `## Open` and the Closed index from ruling records; each Open item gets an id | the Open list is what Chazz reads; it should be short and exact |
| CANON? flags | 158 HTML comments, no roll-up | `tools/canon-flags.py` lists every flag with book, chapter, line, and whether a ruling answers it | the question list for Chazz comes from the text, not from memory |
| Versions | hand table in `notes/versioning.md` | `notes/versions.yaml` (tag, book, date, commit, text_changed, cover, plates, locked, note); `build-book.py` reads it for the imprint and refuses to build an unlisted tag | one source; the table and the PDF cannot disagree |
| Frozen sets | rebuilt by each editor by grep | `tools/frozen.py <book> <tag>` → `notes/frozen/<book>-<tag>.md` (quoted-from lines, closes, dialogue, Chazz restores) | the most expensive repeated step on every pass |
| Ledgers | 8 masters + sheets, kit forms | keep the idiom (one sheet per unit, masters by lens); add B4 and Fairway sheets; mark pre-Draft-4 cites as pointers in the file head | the idiom works; it is only incomplete |
| Plates/gallery | code table + manifests | manifests only; corpus root from one config value | § 2.8 |

### 4.6 Tools as one package

`tools/storykit/` (a Python package with `__main__`, argparse, one `config.toml` at the repo root naming the
manuscript folders, styles, corpus root, outbox, 7 MB cap): `count`, `shapes`, `stats`, `voice`, `grammar`, `frozen`,
`style`, `log` (validate a pass log and total its numbers), `rule`, `canon-flags`, `version`, `build`, `wip`. The
seven existing scripts become subcommands with their logic unchanged; `hannah-list` and `hannah-split` become `style
list` and `style split` driven by the style's targets. Every subcommand has `--json` so a skill can read it.

### 4.7 Repo-local vs portable

| Portable (another story can use as is) | Repo-local (Nevermere's values) |
|---|---|
| the style YAML schema, `style.py`, `voice-stats` reading targets from YAML | the five style files, voice files, benchmarks |
| `sentence-shapes.md` as a schema of capped shapes (the caps are values) | the caps and the named devices |
| `literary-review.md` passes 1-4 | pass 5's canon list, the Book 2/3 reopen lists |
| the role cards (drafter, auditor, editor, reader, fixer, canon-editor, keeper, maker, lead) | the standards file (`.galt/crew/standards.md`), length bands, the journal frame |
| the flow and gates | which books, which tags |
| rulings record shape, versions table shape, frozen-set builder, log validator, canon-flags | the records themselves |
| `build-book.py` + `book.css` with manifests | manifests, corpus paths, covers |
| the ledger idiom and the eight master forms (already the kit's) | the filled ledgers |
| the lessons as card text (claim by name, own scratch, verify reader claims, commit by path) | none |

---

## 5. Build plan

Smallest useful first. Each phase is tested on the pass that follows it.

**Phase 0 (one session; the next book pass uses it).** Three scripts and one document, no restructuring:
- `tools/count.py <files>`: the one prose counter (strip `<!-- -->` and `#` lines; `wc -w`), per file and total,
  `--json`. Every editor wrote this in `/tmp`; the standard defines it (`.galt/crew/standards.md:24`, rule 11).
- `tools/frozen.py <book> <base-tag>`: writes `notes/frozen/<book>-<tag>.md` with every line another book quotes
  (six-word grep across `manuscript/`), every chapter's closing line, every dialogue line's first six words, and Chazz
  restores from `notes/versioning.md`; `tools/frozen.py check <file> <frozen.md>` fails if a frozen line changed.
- `tools/passlog.py <log.md>`: validates a pass log (every entry has `file:line`, old, new, rule; per-chapter table
  totals match `count.py`), prints applied/declined counts.
- `notes/writing-system/flow-tighten.md`: the § 4.4 flow written as the editor's and reader's checklist, replacing the
  method paragraphs now copied into each plan.
Test: run `count.py` and `passlog.py` on the three Draft 3/2 logs from this crew (`notes/book-2-draft-3-log.md` etc.)
and compare to the editors' § Numbers; run `frozen.py` on Book 2 at `book2-draft-2.1` and check it finds the ring
sentences at 06:67 and 20:179 that ruling 171 held. Then the Book 1 Draft 5.1 tag uses all three.

**Phase 1 (styles).** `voice/styles/*.yaml` for the five narrators; `voice-stats.py` reads targets from YAML
(lambdas kept as a fallback until numbers match); benchmark files for Lamar, Sophie, Hark, Hannah under
`voice/benchmarks/` (the passage from ch 1 at the locked tag, cited); Clay's checkable rows added (Joel per 1k, sniff
forms, earphones/hair/sleepwalk presence per Part, first-appearance breakdowns present). `tools/style.py brief|check`.
Test: `style.py check` on all 101 chapter/scene files gives the same `!` rows as today's tool for four narrators; Clay's
rows reproduce the B1 audit's counts (`notes/audits/2026-12-21-book-one-audit.md:27-29`).

**Phase 2 (data).** Rulings 1-173 split into `canon/rulings/NNN-*.md` records by a script (headings → files; the
prose unchanged); `rule.py add|list|propagate`; `notes/versions.yaml` generated from `notes/versioning.md § History`
and read by `build-book.py` for the imprint; `canon-flags.py`. Test: `build-book.py 2` on the next Book 2 tag stamps
the same string as before; `canon-flags.py` lists 158 flags and the lead marks which rulings 171-173 answer.

**Phase 3 (skills).** `.claude/skills/{draft-scene,audit-book,tighten,read-book,fix,rule,tag-and-build,literary-review}/SKILL.md`,
each a procedure over a card and `style.py`; decide tracked vs gitignored (§ 6.1). Test: the Book 4 Draft 2.1 or
Fairway 4.9 pass is run by one session through the skills with no crew; the log validates; the tag builds.

**Phase 4 (roles and flow).** Promote the nine cards to library cards with the lessons as rules; the writer lead card
with the § 4.4 gates; the standards file gains "own scratch dir", "done --uncommitted when the lead commits", "verify
every reader claim". Test: the next crew runs one book pass; zero refused claims for in-plan voice-file lines, zero
scratch collisions, zero `done` refusals.

**Phase 5 (portable package).** `tools/storykit/` with `config.toml`; the seven scripts as subcommands; a second
`config.toml` for a one-chapter test story proves nothing Nevermere-specific is in the code. Test: `storykit style
check` on the test story with a fresh style file.

Phases 0-2 change no prose and no canon. Phase 3 needs § 6.1. Phase 5 is the only one that touches tool layout and
waits for a quiet week.

---

## 6. Decisions only Chazz can make

1. **Where the brain lives.** (a) In the repo, tracked: `.claude/skills/` un-ignored, `voice/styles/`, `canon/`,
   `tools/storykit/`; one clone has everything. (b) In galt cards and a separate rasa.domain.writer package the repo
   installs (the kit's own model, 9cfcd41: "toolkit in .claude/ is gitignored + reinstallable"), so other stories share
   it. (c) Both: schema and tools in the package, values in the repo. I recommend (c); (a) first for speed.
2. **The rulings' home.** Move the 173 rulings into `canon/rulings/` in the repo (git history, grep, cards cite a
   relative path) or keep them in the crew folder and link. The file is the single most-cited source in every card and
   is the only one outside git. I recommend moving.
3. **Frozen by text, not by line.** Keep-verbatim lists become quoted first-words anchored to a tag, and "every
   chapter's closing line" stays frozen by default (it stopped the Draft 3 editors short of target: board 06:46). Or
   release closes to the five-part test. Your call on the default.
4. **Style targets as data.** Rules move to YAML read by the tool (one source) with the voice files keeping the
   prose; or the voice-file tables stay the source and the tool parses them. The YAML is cleaner; the table is what you
   read. I recommend YAML plus a generated table in the voice file.
5. **The verify gate.** Readers are wrong one claim in five (`book-reader.md:24`). Make "fixer verifies in place" a
   hard flow rule (slower, safer) or accept applying reader findings directly on grammar-only passes.
6. **Auditors' write access.** The read-only hook stopped auditors writing their own files and running python; audits
   came as board notes. Allow read-only cards to write only `files/` in the crew folder, or keep the hook and have the
   lead save.
7. **Cover-only versions.** Keep cover rounds as minor tags (fairway 3.1-3.5) or add a `cover` field so the text
   version does not bump. Affects how your notes cite a draft.
8. **The 158 open CANON? flags.** One sweep item that lists them for rulings now (Phase 2 tool), or leave them to
   surface pass by pass.
9. **Which roles are one card.** Fold the three drafter cards into one parameterised by style (recommended), and fold
   shape-reviser and voice-reviser into book-editor; or keep them separate for narrower claims.
10. **Portability timing.** Build the package (Phase 5) now, or after Book 4 Draft 2 and the Fairway lock.

---

## Appendix: what I did not find

- No `.claude/skills/`, `.claude/rules/` or `.claude/agents/` in this worktree; memory says `/literary-review` is
  installed in both clones under a gitignored path. I could not verify it here.
- No benchmark files for Lamar, Sophie, Hark or Hannah under `voice/benchmarks/`.
- No chapter sheets for Book 4 or The Fairway under `ledgers/`.
- No tool that counts prose words the standard's way; each editor wrote one.
- No written frozen set for Hark.
- No record of the kit's skills, rules or agents (`/draft-scene`, `continuity-discipline.md`, `continuity-checker`)
  anywhere in the repo beyond the template files that name them.
- No `galt crew` events for "block" in `board.jsonl` by that key; the auditors' block is recorded in
  `files/R1-book-auditor-book2.md:5` and the manager's note.
