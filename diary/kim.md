# Diary - Kim Ekelund

### Phase 2, Characterisation tests

- 16/12 - 2026:
- I pulled Keylie and Albins latest work and had some problems with onedrive and the python virtual environment, which were resolved. 
- Added five characterisation tests
    - Player cant roll a fourth time
    - Player cant roll after the game ends
    - Player cant hold dice after three rolls
    - Player cant score before rolling
    - Player cant score in an already used category
- I increased the number of passing tests from 66 to 71 and overall coverage from 93% to 96%.
- I identified `old_bonus()` as unused code/dead code.
- Line 155 is uncovered because the end screen appears to intercepts the space key before it reaches the `action_roll()` method. The test still passes since the player cant continue rolling after the game has ended. 
- All 71 tests passed, including linting and formatting checks

[`e0c0975`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/e0c0975)




### Phase 3, Split the code in three parts

- 17/12 - 2026:
- We worked together as a group to split app.py into three separate files: app.py, game.py and scoring.py.
- We agreed that I will be responsible for game.py during Phase 4.
- Together we extracted the following responsibilities into game.py:
    - Game state and initialization
    - Starting a new game
    - Rolling and holding dice
    - Score registration and round progresion
    - Scorecard sums and final score calculations
    - Possible score calculations
    - Checking whether the game has ended
- We moved the scoring rules, categories and bonus calculation into scoring.py.
- We updated app.py to call the methods in Game instead of handling the game logic itself.
- We agreed to preserve the original behaviour and leave bug fixes and further improvements until Phase 4.
- We kept the original code commented out until we had verified that the extracted code worked.
- We encountered some problems during the split:
    - Incorrect import ordering and formatting.
    - Commented-out lines exceeding the maximum line length.
    - An incorrect comparison in roll() involving is_finished(), which was not detected by the characterisation tests.
- We ran the 71 characterisation tests after each extraction to verify that the existing behaviour was preserved.
- We removed the old commented-out code from app.py after completing the separation.
- I pulled the group's latest changes to my own PC and verified that everything worked locally.
- All 71 tests passed in 42.54 seconds, including linting and formatting checks.

Related group commits:

- [`a06591f`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a06591f) - Extract game state, reset and rolling logic.
- [`05eba7d`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/05eba7d) - Extract dice holding logic.
- [`cc2fad8`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/cc2fad8) - Move scoring rules and categories.
- [`ffac8c8`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ffac8c8) - Extract score registration and final score calculations.
- [`46b07c5`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/46b07c5) - Extract scorecard sum and total calculations.
- [`ce79778`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ce79778) - Separate bonus calculation.
- [`1e8d6d2`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/1e8d6d2) - Move possible score calculations.
- [`b56e7c8`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/b56e7c8) - Extract game completion condition.
- [`a94bfca`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a94bfca) - Complete separation of game, scoring and app.
- [`7760fe1`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/7760fe1) - Remove old commented code.
