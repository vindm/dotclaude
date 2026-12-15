# Diagnostic examples

Optional explanations of the operative rules in [operating-discipline](../SKILL.md).
Read the relevant section when a measurement, reversal, or investigation is
misleading; this is not an additional checklist for every task.

## Measurement — the instrument's output is not the fact

A wrong number reported confidently is worse than no number: it redirects the work and nobody
re-checks it. Thirteen failures, each observed more than once.

1. **Read what the command was actually asked, not what it printed.** Zero matches is not "the
   file is absent"; the first characters of an unrelated identifier are not a commit hash; a
   one-level walk of a two-level structure reports orphans that do not exist. In one audit these
   cost five separate over-statements in a single session, each three to five times larger than
   the real figure. Before a number enters a sentence, say what the instrument could NOT see.
2. **Two counts taken either side of your own fix describe a moment that never existed.** Each
   is true; together they are a composite of two worlds. Name the tree a measurement was taken
   on; comparing, take both sides on the same one.
3. **Narrowing a comparison to remove noise can remove the answer.** Twice the rows dropped as
   noise were the ones that disproved the conclusion. After every filter, ask which disagreeing
   case it just made invisible.
4. **A verdict about code comes from running it, not from reading it.** Reasoning over sources
   produced a confident wrong answer twice; a thirty-second run of the real function on real
   input settled it both times.
5. **Measuring and illustrating are different genres, and the clipboard is one.** Real values
   enter a document as proof the problem is real, and travel from there into a test docstring
   and a public repository. Illustrate with the SHAPE, never the value.
6. **Before deleting the original, open the destination.** Not the plan to move it, not the
   commit that says it moved — the receiving file, and the sentence in it.

7. **Two numbers contradict each other only once they share a domain.** «Dashboard says 5,
   report says 14» was presented as proof of a contradiction; it was one month against all
   history. Before calling a difference a defect, state the period, the population and the
   unit both sides are on.
8. **A figure you cannot reproduce is proved unreachable, not merely different.** Enumerate the
   admissible readings of someone else's number and show that none of them lands on it — then
   the finding is «their figure follows no rule we can find», which is actionable, instead of
   «we disagree», which is not.

9. **Two populations fetched under DIFFERENT filters subtract only on paper.** A watch derived
   «what went quiet» as full-set minus live-set, and took the third term from a helper whose
   scope argument was left at its default — so the subtraction mixed a whole-corpus count with
   a two-category one. When a figure comes from a difference, state the filter of every term
   and make them identical, explicitly, even where the default happens to be right today.

**A checklist for reading a document is also a FILTER.** A fork open for three weeks («capital
or loan?») was answered by a statement that had been filed in the folder for three days: the
reading checklist named the lines to extract, so the lines it did not name were not seen. When
a document arrives, run the open questions against it as well as the checklist — and when you
write such a checklist, say that it is a minimum, not the set.

10. **An absent CARRIER is not an absent FACT.** A year of platform emails contained no payout
    notices, and «there is no per-booking breakdown, only monthly totals» went into the task from
    that. The breakdown was sitting in a neighbouring section of the portal already open in the
    browser. The absence of the messenger says nothing about the message.
11. **The sieve of a search is set by the QUESTION, not by what is convenient.** A filter of
    «since March» was inherited from the earliest booking a stale snapshot happened to hold, and
    it silently dropped January — nearly a third of the money. Whatever the filter, reconcile the
    catch against the source's own total before concluding.
12. **The unit of an arrival is the DELIVERY, not the line you managed to parse.** A watch built
    on parsed statement rows would have reported zero for a day whose whole traffic arrived as a
    PDF the parser skips. Measure arrivals by what came in, then say separately how much of it
    you could read.
13. **Two quantities compared must be stamped by ONE clock.** A file's own mtime compared against
    an event date from a journal made a three-day-old model report as two days old, and the suite
    went red at midnight on a branch that had not touched the code. Ask of every quantity whose
    clock stamped it, and put both sides on one projector before comparing.

**A lesson recorded in memory is a lesson NOWHERE.** A runtime's own self-report of twelve misses
in a single morning matched, almost word for word, five lessons it had written into its memory on
earlier mornings. Memory is read when someone chooses to read it; a door RUNS. When a lesson
matters, it becomes a step in the procedure, a field the code consults, or a check that fails —
and the note, at most, records where that door lives.

**The standing question:** every count needs its denominator and its blind spot stated with it.
"N found" is silent about whether the corpus was clean or the search was blind.

## Undoing is doing — a reversal writes, and so does a deletion

The operations that feel like a return to a previous state are ordinary writes, and they get
no review because nobody thinks of them as changes.

1. **A revert needs its own check.** An inverse edit applied to undo an injected defect landed
   on the wrong line and silently swapped two `return`s; every test stayed green and only a
   file hash before and after caught it. Diff the reversal, or hash the file — do not trust
   that undoing cannot break.
2. **`git checkout HEAD <file>` restores the last COMMIT, not "how it was a minute ago".** Used
   to compare a render against the base version, it erased an uncommitted edit of my own. Stash
   or copy first; a comparison is not worth an unrecoverable write.
3. **Filter what was already withdrawn before calling anything a duplicate.** Reading an event
   list without excluding superseded rows produced "duplicates" twice in one day that were
   nothing of the kind.
4. **Open the destination before removing the original** — the receiving record, not the plan
   that says it moved. Twenty-one entries survived a model collapse only because of a backup.

## An explanation that satisfies stops the investigation

A plausible account of a mismatch is the most expensive thing you can produce, because it ends
the search. «It measures the whole box, we measure only the till» explained a cash discrepancy
for weeks and was wrong; testing it took twenty minutes. Likewise: numbers a hundred times too
large were declared corrupt data on a live client, while the header of that same file carried
the unit that explained all of them.

**The rule:** when an explanation arrives that makes the anomaly comfortable, write down what
would have to be true for it to hold, and check that one thing before repeating it to anyone.

## A fix has a blast radius — and the defect class outlives the call you fixed

Five shapes, each met more than once, each cheap to check and expensive to miss.

1. **The fix stayed in the panel you were looking at.** A neighbouring panel on the SAME page
   carried the same defect and its mirror image — deficits diverged in both directions. Grep
   the shape, not the file.
2. **A partial fix leaves the class alive.** An atomic-write fix closed 2 call sites of 18; two
   weeks later the same zero-byte file appeared on an aggregate page. When you fix an instance,
   count the population of the class and say how much of it you covered.
3. **The fix reproduces its own defect one layer up.** «An assertion with no mechanism» was
   fixed in the code, then re-created in the plan, then in the test, then in the migration —
   each time as a claim nothing enforced. After fixing, read your own plan/test/migration for
   the very shape you just removed.
4. **Two correct fixes make a defect at their seam.** Strengthening a check along one axis can
   silently weaken it along another; three forms of this were caught in a single review. When
   two changes land near each other, test the composition, not each half.
5. **Removing a producer drops whatever it alone fed.** Before deleting a render, a panel or a
   subtree, enumerate what it was the ONLY consumer or the ONLY carrier of — a moved subtree
   takes with it the page-level contracts its old place held (overlay scope, ids that were
   unique only there).

**The tell:** a change that "worked" and left one caller, one panel or one layer behind is not
a logic bug — it is a population you never counted.

## A parked list is a warehouse, not a queue

«Known follow-ups needing a decision» is where work goes to die: no owner, no date, and — the
part that actually matters — no condition under which an item LEAVES the list. One such entry
sat untouched for a month and a half in a file everybody read. If you cannot name who acts on
an item and what makes it done, do not park it; either do it, or write it as a task with an
owner, or delete it and accept the loss out loud.

**And a pile is not evidence of neglect until you measure its CONTENTS.** A media directory
holding 165 files read as an unprocessed backlog; by content, 139 were filed, 26 were reviewed
and deliberately not filed with a recorded reason, and zero were pending. A count measures the
janitor, not the filing.
