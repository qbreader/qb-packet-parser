# Fixing up packets

When asked to "fix up the packets" (or similar), edit the files in `packets/` so that they parse completely and correctly, then report what changed. Don't ask for confirmation first.

The user downloads a set with `./bin/download-set.sh`, which also writes `packets/*.txt`. After your edits, they run `./bin/parse-all-txt-files.sh` themselves.

## Rules

- Edit only `packets/*.txt`. Don't write to `output/`.
- Don't run `./bin/convert-to-txt.sh` or `./bin/download-set.sh`. They overwrite `packets/`, including earlier fixes.
- `packets/` is gitignored, so copy it to a new temporary directory before editing. Keep that copy to verify your edits.
- If the parser itself is at fault (in `src/`), explain the problem and ask before changing it.

## Never change question or answer text

This is the most important rule. Question text, leadins, bonus parts, answerlines and moderator notes must stay exactly as the authors wrote them.

The only changes allowed are:

- adding question numbers
- changing the category inside a tag
- adding spaces around parentheses and the powermark

Everything else stays, including wording, spelling, punctuation, capitalization, accents, quote marks, formatting markers and line breaks. This applies even to obvious typos and factual errors: list them in the summary and let the user decide.

If a question can't be parsed without another kind of change, leave it as it is and explain why.

## Checking

Parse into a temporary directory and read the warnings and question counts:

```
out=$(mktemp -d)
for f in packets/*.txt; do ./bin/parse-txt-file.js "$f" > "$out/$(basename "$f" .txt).json"; done
```

Run this before editing and again after. A question can be dropped without any warning, so also compare the counts against the questions and `ANSWER:` lines in each file.

Then confirm that the question content is unchanged, comparing your copy with the edited files:

```
./bin/agent/verify-packets.py <copy> packets
```

It ignores only the allowed changes above. You aren't done until it passes: undo any difference it prints, and don't change the script to make it pass.

## What to fix

### Question numbers

Tossups and bonuses each need a number at the start of the line, such as `1. {b}...`. Tiebreaker and extra packets often have none; number tossups and bonuses separately, each from 1.

### Category tags

Tags look like `<AB, European Literature>`. Keep the initials and change only the category. The valid names are in `src/constants/`.

A `classified as` warning means the parser didn't recognize a tag and guessed. Replace that tag based on the question's content. Past examples:

| Tag | Replace with |
|---|---|
| `Commonwealth Literature` | `British Literature` (including Irish) or `World Literature` |
| `Narratives` | `Mythology` or `Religion` |

Some tags are recognized wrongly and give no warning. `Other Visual Fine Arts` and `Other Auditory Fine Arts` parse as plain Visual or Auditory Fine Arts, but belong under Other Fine Arts: use `Film`, `Architecture`, `Dance`, `Jazz`, `Opera`, `Photography` or `Other Fine Arts, Misc Arts`.

The parser also guesses the subtype of Literature, Other Science and Social Science questions, with no warning. Check `alternate_subcategory` in the parsed JSON, and where it's wrong, add the right one to the tag, such as `<AB, American Literature, Long Fiction>`.

### Spacing

The parser already adds missing spaces around pronunciation guides and after bolded answers, so leave those alone. Fix these if you see them:

- a powermark `(*)` without a space on both sides, which the parser warns about
- any other `(` or `)` stuck to a word, leaving notation like `f(x)` alone

## Summary

End with a short summary:

- tossup and bonus counts per packet, before and after
- what changed, grouped by kind, with counts
- judgment calls worth checking, such as debatable categories
- anything you couldn't fix, including typos or errors you noticed, and any warnings left
- the result of `verify-packets.py`
