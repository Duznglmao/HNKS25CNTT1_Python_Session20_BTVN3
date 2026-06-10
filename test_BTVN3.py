from BTVN3 import determine_winner


def test_team_a_win():
    match = {
        "status": "Completed",
        "score_a": 2,
        "score_b": 0,
        "team_a": "T1",
        "team_b": "GenG"
    }

    assert determine_winner(match) == "T1"


def test_draw_match():
    match = {
        "status": "Completed",
        "score_a": 1,
        "score_b": 1,
        "team_a": "T1",
        "team_b": "GenG"
    }

    assert determine_winner(match) == "Draw"


def test_pending_match():
    match = {
        "status": "Pending",
        "score_a": 0,
        "score_b": 0,
        "team_a": "T1",
        "team_b": "GenG"
    }

    assert determine_winner(match) == "Not Started"