import pytest

from bangla_number_words import taka_in_words, to_bangla_digits, to_bangla_words
from bangla_number_words import main


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (0, "শূন্য"),
        (7, "সাত"),
        (21, "একুশ"),
        (99, "নিরানব্বই"),
        (100, "এক শত"),
        (1234, "এক হাজার দুই শত চৌত্রিশ"),
        (100000, "এক লক্ষ"),
        (150000, "এক লক্ষ পঞ্চাশ হাজার"),
        (10000000, "এক কোটি"),
        (12345678, "এক কোটি তেইশ লক্ষ পঁয়তাল্লিশ হাজার ছয় শত আটাত্তর"),
        (-5, "ঋণাত্মক পাঁচ"),
    ],
)
def test_to_bangla_words(number, expected):
    assert to_bangla_words(number) == expected


def test_to_bangla_words_rejects_non_int():
    with pytest.raises(TypeError):
        to_bangla_words(1.5)  # type: ignore[arg-type]


def test_to_bangla_digits():
    assert to_bangla_digits(2026) == "২০২৬"
    assert to_bangla_digits("Room 404") == "Room ৪০৪"


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (1500, "এক হাজার পাঁচ শত টাকা মাত্র"),
        ("১২৫০.৫০", "এক হাজার দুই শত পঞ্চাশ টাকা পঞ্চাশ পয়সা মাত্র"),
        ("1,000", "এক হাজার টাকা মাত্র"),
    ],
)
def test_taka_in_words(amount, expected):
    assert taka_in_words(amount) == expected


def test_taka_in_words_rejects_bad_amount():
    with pytest.raises(ValueError):
        taka_in_words("abc")
    with pytest.raises(ValueError):
        taka_in_words(-10)


def test_cli(capsys):
    assert main(["150000"]) == 0
    assert capsys.readouterr().out.strip() == "এক লক্ষ পঞ্চাশ হাজার"
    assert main(["--taka", "1500"]) == 0
    assert capsys.readouterr().out.strip() == "এক হাজার পাঁচ শত টাকা মাত্র"
    assert main(["not-a-number"]) == 2
