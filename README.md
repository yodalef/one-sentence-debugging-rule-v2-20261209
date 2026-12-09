# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/yodalef/one-sentence-debugging-rule-v2-20261209/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/yodalef/one-sentence-debugging-rule-v2-20261209/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A single debugging rule, written for the make.fun competition of the same name.

## The rule

Reproduce the bug on a clean machine before changing any code, or you will end up fixing your machine instead of the bug.

## How it works

Run `main.py` and it writes the rule to `/output/entry.txt`. The program
checks the rule against the competition's 200-character limit first, so an
overlong rule fails loudly instead of slipping through.
