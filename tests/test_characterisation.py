"""Characterisation tests: what the game does today, bugs and all, through its user interface."""
# 1. Game initialization and state
# - [ ] Game starts with all five dice showing 0.
# - [X] Game starts with a score of 0.
# - [X] Game starts at round 1 with three rolls available.
# - [ ] No dice are held when starting a new game.
# - [ ] All scorecard categories are initially empty.
# - [ ] Player cannot score before rolling the dice.

# 2. Rolling dice
# - [X] Player roll all five dice ones.
# - [ ] Dice values are always between 1 and 6 (parameterize).
# - [X] Player rolls all five dice three times.
# - [ ] Player cannot roll a fourth time.
# - [ ] Player receives a message when trying to roll with no rolls left.
# - [ ] Held dice retain their values when rolling again.
# - [ ] Unheld dice receive new values when rolling again.
# - [ ] Player holds all five dice and rolls again.
# - [ ] Player receives a message when trying to hold a die before the first roll.
# - [ ] Player cannot hold dice after using all three rolls.

# 3. Holding dice
# - [X] Player cannot hold dice before first roll
# - [ ] Player can hold one die.
# - [ ] Player can release a previously held die.
# - [X] Player can hold all five dice.
# - [ ] Player can hold and release multiple dice independently.
# - [ ] Player cannot change held dice after the third roll.

# 4. Keyboard navigation and input
# Keyboard navigation
# - [ ] Arrow Up moves the cursor one row up.
# - [ ] Arrow Down moves the cursor one row down.
# - [ ] Arrow Left moves the cursor left.
# - [ ] Arrow Right moves the cursor right.
# - [ ] Home moves the cursor to the first row.
# - [ ] End moves the cursor to the last row.
# - [ ] Pressing Arrow Up at the first row is tested.
# - [ ] Pressing Arrow Down at the last row is tested.
# Additional navigation
# - [ ] Page Up moves the cursor one page up.
# - [ ] Page Down moves the cursor one page down.
# - [ ] Ctrl + Home moves the cursor to the top.
# - [ ] Ctrl + End moves the cursor to the bottom.
# Game controls
# - [ ] Space rolls the dice.
# - [ ] Enter selects the currently highlighted category.
# - [ ] Number keys 1–5 hold or release the corresponding die (parameterize).
# - [ ] n starts a new game.
# - [ ] q quits the game.
# - [ ] Pressing an unrelated key does not change the game state.

# 5. Upper section scoring
# Test each category with one, two, three, four and five matching dice.
# - [x] Ones: 1–5 ones give the corresponding points (parameterize).
# - [x] Twos: 1–5 twos give the corresponding points (parameterize).
# - [x] Threes: 1–5 threes give the corresponding points (parameterize).
# - [x] Fours: 1–5 fours give the corresponding points (parameterize).
# - [x] Fives: 1–5 fives give the corresponding points (parameterize).
# - [x] Sixes: 1–5 sixes give the corresponding points (parameterize).

# 6. Lower section scoring
# One pair
# - [X] Two identical dice give points for One pair (parameterize: 1–6).
# - [ ] Three identical dice give points for One pair.
# - [ ] Four identical dice give points for One pair.
# - [X] Two different pairs give points for One pair.
# - [X] Player receives the correct pair score when two different pairs are available.
# Two pairs
# - [X] Two different pairs give points for Two pairs (parameterize).
# - [ ] Four identical dice are tested in Two pairs.
# - [ ] Three pairs are tested in Two pairs (where applicable).
# Three of a kind
# - [X] Three identical dice give points for Three of a kind (parameterize: 1–6).
# - [ ] Four identical dice give points for Three of a kind.
# - [ ] Five identical dice give points for Three of a kind.
# Four of a kind
# - [X] Four identical dice give points for Four of a kind (parameterize: 1–6).
# - [ ] Five identical dice give points for Four of a kind.
# Straights
# - [X] Dice showing 1, 2, 3, 4, 5 give 15 points for Small straight.
# - [X] Dice showing 2, 3, 4, 5, 6 give 20 points for Large straight.
# - [ ] Small straight with a duplicate value is tested.
# - [ ] Large straight with a duplicate value is tested.
# Full house
# - [X] Two dice of one value and three of another give points for Full house.
# - [ ] Five identical dice are tested in Full house.
# Chance
# - [X] Chance adds up the values of all five dice.
# Yatzy
# - [X] Five identical dice give 50 points for Yatzy.

# 7. Scorecard and score validation
# - [x] All category scores are added to the total score.
# - [ ] A category cannot be scored more than once.
# - [x] Player can score zero points in a category.
# - [x] Player cannot select Sum as a scoring category.
# - [x] Player cannot select Bonus as a scoring category.
# - [x] Player cannot select Total as a scoring category.
# - [ ] Possible scores are displayed after rolling the dice.
# - [ ] Possible scores are cleared after scoring a category.
# - [ ] Scorecard updates correctly after scoring a category.

# 8. Upper section sum and bonus
# - [X] Upper section score of 62 does not give a bonus.
# - [X] Upper section score of exactly 63 is tested.
# - [X] Upper section score of 64 gives a 50-point bonus.
# - [X] Upper section score of more than 63 gives a 50-point bonus.
# - [X] Bonus is included in the total score.
# - [ ] Bonus is displayed correctly on the scorecard.
# - [ ] Bonus is displayed correctly on the end screen.

# 9. Game progression and completion
# - [x] Player completes all 15 categories.
# - [x] Game ends after all 15 categories have been scored.
# - [x] Player cannot continue scoring after the game ends.
# - [x] Final score includes all category scores and bonus.
# - [x] Upper section score is displayed correctly at the end.

# 10. End screen and final score messages
# - [X] Final score below 150 displays "Better luck next time."
# - [X] Final score from 150–199 displays "Not bad. The dice were against you."
# - [X] Final score from 200–249 displays "Good game."
# - [X] Final score from 250–299 displays "Very good! The dice liked you."
# - [X] Final score of 300 or higher displays "Outstanding! A score for the wall."

# 11. New game and reset
# - [x] Player presses n on the end screen and starts a new game.
# - [x] New game resets all dice to 0.
# - [x] New game resets all held dice.
# - [x] New game resets all category scores.
# - [x] New game resets the total score.
# - [x] New game resets the round to 1.
# - [x] New game restores three available rolls.
# - [x] New game clears the previous game status message.
# - [ ] Player presses q on the end screen and quits instead of starting a new game.

import asyncio

import pytest
from textual.widgets import Static

from helper import choose, hold, roll
from yatzy.app import EndScreen, YatzyApp


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


# 1. Game initialization and state
def test_game_starts_with_a_score_of_0(play):
    screen = play([], [])

    assert screen.scores["Total"] == "0"
    assert "Round 1 of 15" in screen.info


def test_game_starts_at_round_1_with_three_rolls(play):
    screen = play([], [])
    assert "Round 1 of 15" in screen.info


# 2. Rolling dice
def test_player_rolls_all_five_dice_ones(play):
    screen = play([1, 2, 3, 4, 5], roll())

    assert "Rolls ● ● ○" in screen.info
    assert screen.status == "Hold dice with 1-5 and roll again, or score."
    assert screen.dice == [1, 2, 3, 4, 5]


def test_player_rolls_all_five_dice_three_times(play):
    screen = play([1, 2, 3, 4, 5] * 3, roll() * 3)

    assert "Round 1 of 15" in screen.info
    assert "○ ○ ○" in screen.info
    assert screen.status == "Choose a category and press enter."
    assert screen.dice == [1, 2, 3, 4, 5]


def test_player_cannot_roll_a_fourth_time(play):
    screen = play([1, 2, 3, 4, 5] * 3, roll() * 4)

    assert "Round 1 of 15" in screen.info
    assert "○ ○ ○" in screen.info
    assert screen.status == "No rolls left: choose a category and press enter."
    assert screen.dice == [1, 2, 3, 4, 5]


# 3. Holding dice
def test_player_cannot_hold_dice_before_first_roll(play):
    screen = play([1, 2, 3, 4, 5], hold(1, 2, 3, 4, 5))

    assert "Round 1 of 15" and "Rolls ● ● ●" in screen.info
    assert screen.status == "Roll the dice first."
    assert screen.dice == [0, 0, 0, 0, 0]


def test_player_can_hold_all_five_dice_after_one_roll(play):
    screen = play([1, 2, 3, 4, 5], roll() + hold(1, 2, 3, 4, 5))

    assert screen.dice == [1, 2, 3, 4, 5]
    assert screen.held == [True, True, True, True, True]
    assert "Rolls ● ● ○" in screen.info
    assert screen.status == ""


def test_player_cannot_hold_dice_after_three_rolls(play):
    screen = play([1, 2, 3, 4, 5] * 3, roll() * 3 + hold(1))

    assert "Round 1 of 15" in screen.info
    assert "○ ○ ○" in screen.info
    assert screen.status == "No rolls left: choose a category."
    assert screen.dice == [1, 2, 3, 4, 5]
    assert screen.held == [False] * 5


# 5. Upper section scoring
@pytest.mark.parametrize(
    "category, dice, expected",
    [
        ("Ones", [1, 2, 3, 4, 5], 1),
        ("Twos", [2, 2, 1, 1, 1], 4),
        ("Threes", [3, 3, 3, 1, 1], 9),
        ("Fours", [4, 4, 4, 4, 1], 16),
        ("Fives", [5, 5, 5, 5, 5], 25),
        ("Sixes", [6, 6, 6, 6, 6], 30),
    ],
)
def test_upper_section_scoring(play, category, dice, expected):
    screen = play(dice, roll() + choose(category))

    assert screen.scores[category] == str(expected)


# 6. Lower section scoring
categories = {
    "One pair": lambda value: value * 2,
    "Three of a kind": lambda value: value * 3,
    "Four of a kind": lambda value: value * 4,
    "Yatzy": lambda value: 50,
}

test_cases = [
    (category, [value] * 5, calculate(value))
    for value in range(1, 7)
    for category, calculate in categories.items()
]


@pytest.mark.parametrize("category, dice, expected", test_cases)
def test_identical_dice_give_correct_points(play, category, dice, expected):
    screen = play(dice, roll() + choose(category))

    assert screen.scores[category] == str(expected)


def test_two_different_pairs_give_points_for_one_pair(play):
    screen = play([6, 6, 2, 1, 1], roll() + choose("One pair"))

    assert screen.scores["One pair"] == "2"


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 1, 2, 2, 5], 6),
        ([2, 2, 3, 3, 5], 10),
        ([3, 3, 4, 4, 1], 14),
        ([4, 4, 5, 5, 1], 18),
        ([5, 5, 6, 6, 1], 22),
        ([6, 6, 1, 1, 3], 14),
    ],
)
def test_two_pairs_give_correct_points(play, dice, expected):
    screen = play(dice, roll() + choose("Two pairs"))

    assert screen.scores["Two pairs"] == str(expected)


def test_dice_showing_1_to_5_give_15_points_for_small_straight(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Small straight"))

    assert screen.scores["Small straight"] == "15"


def test_dice_showing_2_to_6_give_20_points_for_large_straight(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Large straight"))

    assert screen.scores["Large straight"] == "20"


def test_two_dice_of_one_value_and_three_of_another_give_points_for_full_house(play):
    screen = play([2, 2, 4, 4, 4], roll() + choose("Full house"))

    assert screen.scores["Full house"] == "16"


def test_chance_adds_up_the_values_of_all_five_dice(play):
    screen = play([1, 4, 6, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "20"


# 7. Scorecard and score validation


def test_player_cannot_score_before_rolling(play):
    screen = play([], choose("Chance"))

    assert screen.status == "Roll the dice first."
    assert screen.scores["Chance"] == ""
    assert screen.scores["Total"] == "0"
    assert "Round 1 of 15" in screen.info


def test_all_category_scores_added_to_total_score(play):
    screen = play(
        [1, 1, 2, 3, 4] + [2, 2, 3, 4, 5],
        roll() + choose("Ones") + roll() + choose("Twos"),
    )

    assert screen.scores["Ones"] == "2"
    assert screen.scores["Twos"] == "4"
    assert screen.scores["Total"] == "6"


def test_player_cannot_score_in_an_already_used_category(play):
    screen = play(
        [1, 2, 3, 4, 5] + [6, 6, 6, 6, 6],
        roll() + choose("Chance") + roll() + choose("Chance"),
    )

    assert screen.status == "Chance is already used. Choose another category."
    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert "Round 2 of 15" in screen.info


def test_player_can_score_zero_points_in_a_category(play):
    screen = play([2, 3, 4, 5, 6], roll() + choose("Ones"))

    assert screen.scores["Ones"] == "0"
    assert screen.scores["Total"] == "0"


@pytest.mark.parametrize(
    "category, expected",
    [
        ("Sum", "0"),
        ("Bonus", ""),
        ("Total", "0"),
    ],
)
def test_player_cannot_select_sum_bonus_or_total_as_a_scoring_category(play, category, expected):
    screen = play([1, 2, 3, 4, 5], roll() + choose(category))

    assert screen.scores[category] == expected


# 8. Upper section sum and bonus
def test_upper_section_score_of_62_does_not_give_a_bonus(play):
    dice = (
        [6, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [4, 4, 4, 3, 3]
        + [5, 5, 5, 5, 1]
        + [6, 6, 6, 6, 6]
    )

    keys = (
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes")
    )

    screen = play(dice, keys)

    assert screen.scores["Sum"] == "62"
    assert screen.scores["Bonus"] == ""


def test_upper_section_score_of_63_does_not_give_a_bonus(play):
    dice = (
        [1, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [4, 4, 4, 3, 3]
        + [5, 5, 5, 5, 1]
        + [6, 6, 6, 6, 6]
    )

    keys = (
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes")
    )

    screen = play(dice, keys)

    assert screen.scores["Sum"] == "63"
    assert screen.scores["Bonus"] == ""


def test_upper_section_score_of_64_do_give_a_50_point_bonus(play):
    dice = (
        [1, 1, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [6, 6, 6, 6, 6]
        + [4, 4, 4, 3, 3]
        + [5, 5, 5, 5, 1]
        + [6, 6, 6, 6, 6]
    )

    keys = (
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes")
    )

    screen = play(dice, keys)

    assert screen.scores["Sum"] == "64"
    assert screen.scores["Bonus"] == "50"
    assert screen.scores["Total"] == "114"


# 9. Game progression and completion
def test_player_completes_all_15_categories(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]

    screen = play(dice, actions)

    assert screen.final is not None


def test_final_score_and_upper_section_score_are_displayed_correctly(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]

    screen = play(dice, actions)

    assert screen.final
    assert "Upper section: 15" in screen.details
    assert "Bonus: no" in screen.details


def test_player_cannot_continue_scoring_after_game_ends(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]
    actions.append("enter")

    screen = play(dice, actions)

    assert screen.final is not None


def test_player_cannot_roll_after_game_ends(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]
    actions.append("space")

    screen = play(dice, actions)

    assert screen.final is not None


# 10. End screen and final score messages
@pytest.mark.parametrize(
    "score, expected",
    [
        (149, "Better luck next time."),
        (179, "Not bad. The dice were against you."),
        (220, "Good game."),
        (270, "Very good! The dice liked you."),
        (320, "Outstanding! A score for the wall."),
    ],
)
def test_final_score_displays_correct_message(score, expected):

    async def run_test():
        app = YatzyApp()

        async with app.run_test() as pilot:
            app.push_screen(EndScreen(score, 0, False))
            await pilot.pause()

            verdict = app.screen.query_one("#verdict", Static)

            assert str(verdict.content) == expected

    asyncio.run(run_test())


# 11. New game and reset
def test_player_presses_n_on_endscreen_and_starts_new_game(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]
    actions.append("n")

    screen = play(dice, actions)

    assert screen.final is None


def test_new_game_resets_game_state(play):
    categories = [
        "Ones",
        "Twos",
        "Threes",
        "Fours",
        "Fives",
        "Sixes",
        "One pair",
        "Two pairs",
        "Three of a kind",
        "Four of a kind",
        "Small straight",
        "Large straight",
        "Full house",
        "Chance",
        "Yatzy",
    ]

    rounds = len(categories)
    dice = [1, 2, 3, 4, 5] * rounds
    actions = [action for category in categories for action in roll() + choose(category)]
    actions.append("n")

    screen = play(dice, actions)

    assert screen.dice == [0, 0, 0, 0, 0]
    assert screen.held == [False, False, False, False, False]
    assert all(screen.scores[category] == "" for category in categories)
    assert screen.scores["Total"] == "0"
    assert screen.info.startswith("Round 1 of 15")
    assert "Rolls ● ● ●" in screen.info
    assert screen.status == "A new game. Press space to roll the dice."
