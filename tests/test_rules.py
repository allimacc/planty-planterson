"""Tests for the watering rules."""

from planty.rules import days_text


def test_days_text_one_day():
    assert days_text(1) == "1 day"


def test_days_text_several_days():
    assert days_text(3) == "3 days"