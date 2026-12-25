import pytest

from yatzy.scoring import score, bonus


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([1, 2, 3, 4, 5], 1),
            ([1, 1, 3, 4, 5], 2),
            ([1, 1, 1, 4, 5], 3),
            ([1, 1, 1, 1, 5], 4),
            ([1, 1, 1, 1, 1], 5),
        ],
)
def test_upper_score_of_ones(dice, expected):
    assert score("Ones", dice) == expected


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([2, 3, 4, 5, 6], 2),
            ([2, 2, 4, 5, 6], 4),
            ([2, 2, 2, 5, 6], 6),
            ([2, 2, 2, 2, 6], 8),
            ([2, 2, 2, 2, 2], 10),
        ],
)
def test_upper_score_of_twos(dice, expected):
    assert score("Twos", dice) == expected


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([3, 4, 5, 6, 1], 3),
            ([3, 3, 5, 6, 1], 6),
            ([3, 3, 3, 6, 1], 9),
            ([3, 3, 3, 3, 1], 12),
            ([3, 3, 3, 3, 3], 15),
        ],
)
def test_upper_score_of_threes(dice, expected):
    assert score("Threes", dice) == expected


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([4, 5, 6, 1, 2], 4),
            ([4, 4, 6, 1, 2], 8),
            ([4, 4, 4, 1, 2], 12),
            ([4, 4, 4, 4, 2], 16),
            ([4, 4, 4, 4, 4], 20),
        ],
)
def test_upper_score_of_fours(dice, expected):
    assert score("Fours", dice) == expected


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([5, 6, 1, 2, 3], 5),
            ([5, 5, 1, 2, 3], 10),
            ([5, 5, 5, 2, 3], 15),
            ([5, 5, 5, 5, 3], 20),
            ([5, 5, 5, 5, 5], 25),
        ],
)
def test_upper_score_of_fives(dice, expected):
    assert score("Fives", dice) == expected


@pytest.mark.parametrize(
        "dice, expected",
        [
            ([6, 1, 2, 3, 4], 6),
            ([6, 6, 2, 3, 4], 12),
            ([6, 6, 6, 3, 4], 18),
            ([6, 6, 6, 6, 4], 24),
            ([6, 6, 6, 6, 6], 30),
        ],
)
def test_upper_score_of_sixes(dice, expected):
    assert score("Sixes", dice) == expected


@pytest.mark.parametrize(
    "upper_score, expected",
    [
        (62, 0),
        pytest.param(
            63, 50, 
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: bonus should be awarded at 63 points"
            ),
        ),
        (64, 50),
        (65, 50),
    ],
)
def test_upper_score_bonus(upper_score, expected):
    assert bonus(upper_score) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([2, 2, 3, 4, 5], 4),
        ([6, 6, 2, 3, 4], 12),
        ([3, 3, 3, 4, 5], 6),
        ([5, 5, 5, 5, 2], 10),
        ([6, 1, 2, 6, 5], 12),
        pytest.param(
            [6, 6, 1, 1, 3], 12,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: should return the highest pair"
            ),
        ),
        pytest.param(
            [1, 1, 6, 6, 3], 12,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: should return the highest pair"
            ),
        ),
        pytest.param(
            [2, 2, 5, 5, 1], 10,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: should return the highest pair"
            ),
        ),
        pytest.param(
            [3, 3, 4, 4, 6], 8,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: should return the highest pair"
            ),
        ),
    ],
)
def test_score_for_one_pair(dice, expected):
    assert score("One pair", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([1, 1, 2, 2, 5], 6),
        ([2, 2, 3, 3, 5], 10),
        ([5, 5, 6, 6, 1], 22),
        ([1, 1, 1, 2, 2], 6),
        pytest.param(
            [3, 3, 3, 3, 5], 0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: four identical dice are incorrectly counted as two pairs"
            ),
        ),
        pytest.param(
            [4, 4, 4, 4, 4], 0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: five identical dice are incorrectly counted as two pairs"
            ),
        ),
        ([6, 6, 1, 1, 3], 14),
        ([1, 1, 6, 6, 3], 14),
        ([3, 6, 3, 6, 1], 18),
    ],
)
def test_score_for_two_pairs(dice, expected):
    assert score("Two pairs", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([2, 2, 2, 4, 5], 6),
        ([4, 4, 4, 1, 2], 12),
        ([6, 6, 6, 2, 3], 18),
        ([5, 5, 5, 5, 2], 15),
        ([3, 3, 3, 3, 3], 9),
        ([2, 2, 2, 5, 5], 6),
    ],
)
def test_score_for_three_of_a_kind(dice, expected):
    assert score("Three of a kind", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([2, 2, 2, 2, 5], 8),
        ([4, 4, 4, 4, 2], 16),
        ([6, 6, 6, 6, 3], 24),
        ([5, 5, 5, 5, 2], 20),
        ([3, 3, 3, 3, 3], 12),
    ],
)
def test_score_for_four_of_a_kind(dice, expected):
    assert score("Four of a kind", dice) == expected

@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 4], 0),
        ([1, 2, 3, 4, 5], 15),
        ([2, 3, 4, 5, 6], 0),
        ([1, 2, 3, 4, 6], 0),
        ([1, 2, 2, 4, 5], 0),
    ],
)
def test_score_for_small_straight(dice, expected):
    assert score("Small straight", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 0),
        ([2, 3, 4, 5, 6], 20),
        ([2, 2, 4, 5, 6], 0),
        ([2, 3, 4, 1, 6], 0),
        ([2, 3, 3, 4, 5], 0),
    ],
)
def test_score_for_large_straight(dice, expected):
    assert score("Large straight", dice) == expected

@pytest.mark.parametrize(
    "dice, expected",
    [
        ([2, 2, 3, 3, 3], 13),
        ([1, 1, 4, 4, 4], 14),
        ([6, 6, 6, 2, 2], 22),
        ([1, 2, 3, 4, 5], 0),
        ([3, 3, 3, 3, 5], 0),
        pytest.param(
            [4, 4, 4, 4, 4], 0,
            marks=pytest.mark.xfail(
                strict=True,
                reason="bug: five identical dice are incorrectly counted as full house"
            ),
        ),
        ([2, 2, 2, 3, 4], 0),
        ([2, 2, 3, 3, 4], 0),
    ],
)
def test_score_for_full_house(dice, expected):
    assert score("Full house", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 2, 3, 4, 5], 15),
        ([6, 6, 6, 6, 6], 30),
        ([1, 1, 2, 3, 4], 11),
        ([2, 3, 4, 5, 6], 20),
    ],
)
def test_score_for_chance(dice, expected):
    assert score("Chance", dice) == expected


@pytest.mark.parametrize(
    "dice, expected",
    [
        ([1, 1, 1, 1, 1], 50),
        ([6, 6, 6, 6, 6], 50),
        ([3, 3, 3, 3, 3], 50),
        ([2, 2, 2, 2, 5], 0),
        ([4, 4, 4, 5, 5], 0),
        ([1, 2, 3, 4, 5], 0),
        ([6, 6, 6, 6, 1], 0),
    ],
)
def test_score_for_yatzy(dice, expected):
    assert score("Yatzy", dice) == expected