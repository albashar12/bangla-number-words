import pytest

from bangla_number_words import (
    decimal_in_words,
    from_bangla_digits,
    parse_bangla_words,
    ordinal_in_words,
    taka_in_words,
    to_bangla_digits,
    to_bangla_words,
)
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


@pytest.mark.parametrize(
    ("number", "expected"),
    [(1, "প্রথম"), (3, "তৃতীয়"), (10, "দশম"), (11, "একাদশ"), (25, "পঁচিশতম")],
)
def test_ordinal_in_words(number, expected):
    assert ordinal_in_words(number) == expected


def test_ordinal_rejects_zero():
    with pytest.raises(ValueError):
        ordinal_in_words(0)


@pytest.mark.parametrize(
    ("value", "expected"),
    [("12.34", "বারো দশমিক তিন চার"), ("০.৫", "শূন্য দশমিক পাঁচ"), (7, "সাত")],
)
def test_decimal_in_words(value, expected):
    assert decimal_in_words(value) == expected

@pytest.mark.parametrize(
    ("text", "expected"),
    [("শূন্য", 0), ("এক লক্ষ পঞ্চাশ হাজার", 150000),
     ("এক হাজার দুই শত চৌত্রিশ", 1234), ("এক কোটি", 10000000),
     ("ঋণাত্মক পাঁচ", -5)],
)
def test_parse_bangla_words(text, expected):
    assert parse_bangla_words(text) == expected


def test_parse_bangla_words_roundtrip():
    for number in [7, 99, 1234, 150000, 12345678, 1230000000,
                   2000000000, 12345678901, -1230000000]:
        assert parse_bangla_words(to_bangla_words(number)) == number


def test_from_bangla_digits():
    assert from_bangla_digits("সাল ২০২৬") == "সাল 2026"


def test_parse_bangla_words_lakh_spelling():
    # লাখ is how most people write it; লক্ষ is the formal spelling.
    assert parse_bangla_words("এক লাখ পঞ্চাশ হাজার") == 150000


@pytest.mark.parametrize(
    "text", ["এক এক", "ঋণাত্মক", "হাজার লক্ষ", "এক হাজার দুই হাজার", ""])
def test_parse_bangla_words_rejects_bad_input(text):
    with pytest.raises(ValueError):
        parse_bangla_words(text)


def test_parse_bangla_words_nested_crore_roundtrip():
    # to_bangla_words() builds very large numbers by nesting কোটি;
    # parse must read its own output back at any size.
    for number in [10**14, 200000030000000, 123456789012345678]:
        assert parse_bangla_words(to_bangla_words(number)) == number
    assert parse_bangla_words("এক কোটি কোটি") == 10**14
    assert parse_bangla_words("দুই কোটি তিন কোটি") == 200000030000000


def test_parse_bangla_words_negative_zero():
    assert parse_bangla_words("ঋণাত্মক শূন্য") == 0


def test_taka_and_decimal_lenient_forms():
    assert taka_in_words(".50") == "শূন্য টাকা পঞ্চাশ পয়সা মাত্র"
    assert taka_in_words("+500") == "পাঁচ শত টাকা মাত্র"
    assert decimal_in_words(".5") == "শূন্য দশমিক পাঁচ"
    assert decimal_in_words("12.") == "বারো"
    assert decimal_in_words(1e16) == to_bangla_words(10**16)


def test_ordinal_round_numbers():
    assert ordinal_in_words(100) == "শততম"
    assert ordinal_in_words(1000) == "সহস্রতম"


def test_cli_parse_and_conflicting_modes(capsys):
    assert main(["--parse", "এক লক্ষ পঞ্চাশ হাজার"]) == 0
    assert capsys.readouterr().out.strip() == "150000"
    import pytest

    with pytest.raises(SystemExit):
        main(["5", "--taka", "--ordinal"])
