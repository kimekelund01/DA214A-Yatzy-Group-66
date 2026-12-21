# Assignment 2: *Group 66*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| *Kim* | *game* |
| *Keylie* | *scoring* |
| *Albin* | *app* |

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

### Phase 2 - Characterisation tests
Before splitting the code we wrote characterisation tests through the user interface to capture the existing behavior of the game, including known bugs. We ended with 71 passing tests and 96% overall coverage before the split. 

### Phase 3 - Splitting the code
We sat together and worked to split the original app.py into three seperate modules with clear responsibilities. 
- scoring.py: Contains the categories, score(c, d) for calculating category points and bonus(u) for calculating bonus points. 
- game.py: Contains the Game class, which manages game state, rolling, holding dice, score registration, round progression, scorecard calculations and game completion. 
- app.py: Handles the user interface, keyboard inputs, player messages, scorecard display and end screen. 

App creates a Game object and calls its methods to perform player actions. Game uses the functions in scoring.py to calculate points and bonuses. Game provides the resulting state and scores to App which displays them. 

We split the code step by step and ran uv run poe check after each completed extraction. We deliberately kept the existing game behavior and the scoring rules unchanged, leaving bug fixes and further improvements until phase 4. 

After completing the split, all 71 characterisation tests passed, including linting and formatting checks.

Related commits:
- a06591f - Extract game state, reset and rolling logic.
- cc2fad8 - Move scoring rules and categories.
- ffac8c8 - Extract score registration and final score calculations.
- a94bfca - Complete separation of game, scoring and app.
- 7760fe1 - Remove old commented code.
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
