"""Unit tests for the Game class."""

from yatzy.game import Game


def test_game_initial_state():
    game = Game()

    assert game.d == [0, 0, 0, 0, 0]
    assert game.h == [False, False, False, False, False]
    assert game.r == 3
    assert game.sc == {}
    assert game.turn == 1
    assert game.msg == ""


def test_player_can_roll_three_times():
    game = Game()

    game.roll()
    assert game.r == 2

    game.roll()
    assert game.r == 1

    game.roll()
    assert game.r == 0
