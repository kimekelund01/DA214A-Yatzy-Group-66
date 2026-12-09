# Assignment 2: *Group 66*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| *Kim* | *scoring, game or app* |
| *Keylie* | |
| *Albin* | |

## What we found
<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, and
the bugs you found by playing and by reading.
-->
### The four layers
- Scoring line 238-284, 2 methods
- Dice line 149-175, 2 methods
- Game state, methods: new_game()
- User interface
### Code smells
- many if statements line 150-260
- many nested decisions line 107-115
- functions with many responsibilities line 177-236, 238-281, 286-342
### What makes the code hard to test
- many behavioural dependencies 
### Bugs found
When we started playing we soon noticed several bugs. First one we noticed was that when getting exactly 63 points, you did not get the bonus points. According to rules we were supossed to get 50 bonus points from 63 score and up, from the ipper level. But if you land exactly on 63, you do not get the bonus points. 

When getting 2 pairs in a dice roll, the "One pair" category defaults to the low pair, instead of the highest. 

When holding all dice, we can still do 2 more ghost rolls. 

Once finishing a game, we can press "n" for a new game, but "q" for quit doesnt work. 


## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
