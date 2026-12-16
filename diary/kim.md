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