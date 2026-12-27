from main import LINE


def test_line_length():
    assert 1 <= len(LINE) <= 180


def test_single_line():
    assert "\n" not in LINE.strip()
    assert LINE.strip() == LINE


def test_mentions_99_percent():
    low = LINE.lower()
    assert "99" in low or "ninety-nine" in low or "percent" in low


if __name__ == "__main__":
    test_line_length()
    test_single_line()
    test_mentions_99_percent()
    print("all tests passed:", len(LINE), "chars")
