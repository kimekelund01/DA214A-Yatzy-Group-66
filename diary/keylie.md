# Diary - Keylie Seth

### Phase 2, Characterisation tests
- 13/12 - 2026: We wrote characterisation tests for most scenarios in the code and managed to get a 93% coverage with 66 passing tests ([`ba23c44`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ba23c44) - [`9ada894`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/ba23c44)). Left is to try a few scenarios for the lines of code that is not run during current tests, to potentially increase the coverage further.

### Phase 3, Split the code
- 17/12 – 2026: The whole group sat together and discussed how to divide the original code into three separate parts for refactoring. We decided that I would handle the scoring system in [`scoring.py`](../src/yatzy/scoring.py), Kim would refactor the game logic in [`game.py`](../src/yatzy/game.py), and Albin would work on [`app.py`](../src/yatzy/.py), focusing on user input and keyboard interactions.
Besides dividing the work, we identified "Long Function" as a code smell and used Extract Function and Split Phase as refactoring methods to divide the code into three separate files ([`a06591f`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a06591f)-[`a94bfca`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/a94bfca)). It is in one of these three files that we will work independently on refactoring our assigned parts of the program.
The next step for me is to further identify code smells in my part of the code and then start the refactoring process.

### Phase 4, Improve your part
    1. [X] Identify code smells
    2. [X] Write tests for each category with 'pytest.mark.parametrize'
    3. [X] Fix each bug as a change of its own: a test that shows 
           it, red, then the fix, green
    4. [ ] Refactor the code
    5. [ ] Verify that everything works as it should

- 21/12 - 2026: I identified and documented the code smells to be refactored ([`eb14a9b`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/eb14a9b)) in [`scoring.py`](../src/yatzy/scoring.py). I also created the checklist above to outline the steps and the order in which I will work through them. I will check off each step as I progress.

- 25/12 - 2026: Created [`test_scoring.py`](../tests/test_scoring.py) and wrote unit tests for all scoring categories, incuding bonus functionality ([`09f8fdc`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/09f8fdc) - [`c397723`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/c397723)). While writing the unit tests, I identified four bugs. I marked all of them with `@pytest.mark.xfail(strict=True, reason="bug: ...")` and committed them as expected failures. 
    
    Once all unit tests were written, I went back and worked on the bugs. I addressed them separately by removing the xfail marker and modified the code in scoring.py until the corresponding test passed. I then committed each bug fix separately. In some cases, fixing a bug also changed the outcome of a characterisation test in [`test_characterisation.py`](../tests/test_characterisation.py). When this happened, I updated the affected test to reflect the program's new behaviour. 

    The bugs, along with their corresponding red and green commits, can be found below.

| Bugs | Red commit | | Green commit |
|:----|:---:|----|:----:|
| Bonus: 63 points gave no bonus | [`065af04`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/065af04) |⟶| [`1e7a7ab`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/1e7a7ab) |
| One pair: Did not return highest pair | [`d1580a2`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/d1580a2) |⟶| [`e711e33`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/e711e33) |
| Two pairs: Four and five identical dice gave scores | [`0697b9e`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/0697b9e) |⟶| [`7bb793b`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/7bb793b) |
| Full house: Five identical dice gave a score | [`b888c5b`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/b888c5b) |⟶| [`1e2f58b`](https://github.com/kimekelund01/DA214A-Yatzy-Group-66/commit/1e2f58b) | 


