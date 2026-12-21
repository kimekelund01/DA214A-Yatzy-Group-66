# Diary - Keylie Seth

### Phase 2, Characterisation tests
- 13/12 - 2026: We wrote characterisation tests for most scenarios in the code and managed to get a 93% coverage with 66 passing tests ([`ba23c44`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ba23c44) - [`9ada894`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ba23c44)). Left is to try a few scenarios for the lines of code that is not run during current tests, to potentially increase the coverage further.

### Phase 3, Split the code
- 17/12 – 2026: The whole group sat together and discussed how to divide the original code into three separate parts for refactoring. We decided that I would handle the scoring system in [`scoring.py`](../src/yatzy/scoring.py), Kim would refactor the game logic in [`game.py`](../src/yatzy/game.py), and Albin would work on [`app.py`](../src/yatzy/.py), focusing on user input and keyboard interactions.
Besides dividing the work, we identified "Long Function" as a code smell and used Extract Function and Split Phase as refactoring methods to divide the code into three separate files ([`a06591f`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a06591f)-[`a94bfca`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a94bfca)). It is in one of these three files that we will work independently on refactoring our assigned parts of the program.
The next step for me is to further identify code smells in my part of the code and then start the refactoring process.

### Phase 4, Improve your part
    1. [X] Identify code smells
    2. [ ] Write tests for each category with 'pytest.mark.parametrize'
    3. [ ] Fix each bug as a change of its own: a test that shows 
           it, red, then the fix, green
    4. [ ] Refactor the code
    5. [ ] Verify that everything works as it should

- 21/12 - 2026: I identified and documented the code smells to be refactored ([`eb14a9b`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/eb14a9b)) in [`scoring.py`](../src/yatzy/scoring.py). I also created the checklist above to outline the steps and the order in which I will work through them. I will check off each step as I progress.

