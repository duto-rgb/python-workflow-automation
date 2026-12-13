import sys

import pytest

from clean_csv import clean_rows, main
from organize_files import apply_moves, plan_moves


def test_clean_rows_trims_and_dedupes():
    rows = [[" Full Name ", "City"], ["  Ann   Lee ", "Nakuru"], ["Ann Lee", "Nakuru"], ["", " "]]
    assert clean_rows(rows) == [["full_name", "city"], ["Ann Lee", "Nakuru"]]


def test_clean_rows_empty_input():
    assert clean_rows([]) == []


def test_preview_does_not_move(tmp_path):
    (tmp_path / "a.TXT").write_text("x")
    moves = plan_moves(tmp_path)
    assert moves[0][1] == tmp_path / "txt" / "a.TXT"
    assert (tmp_path / "a.TXT").exists()


def test_apply_never_overwrites(tmp_path):
    (tmp_path / "txt").mkdir()
    (tmp_path / "txt" / "a.txt").write_text("old")
    (tmp_path / "a.txt").write_text("new")
    assert apply_moves(plan_moves(tmp_path)) == 0
    assert (tmp_path / "txt" / "a.txt").read_text() == "old"


def test_same_input_and_output_is_refused(tmp_path, monkeypatch):
    path = tmp_path / "s.csv"
    path.write_text("a\n1\n1\n")
    monkeypatch.setattr(sys, "argv", ["clean_csv.py", str(path), str(path)])
    with pytest.raises(SystemExit):
        main()
    assert path.read_text() == "a\n1\n1\n"
