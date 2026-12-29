"""Convert numbers to Bangla words and Bangla digits.

A small, dependency-free library for Bangladeshi and West Bengali
developers who need amounts in words for invoices, receipts, school
projects, and forms -- using the lakh/crore system people actually
speak, not the Western thousand/million system.
"""


from __future__ import annotations

__all__ = [
    "decimal_in_words",
    "main",
    "from_bangla_digits",
    "ordinal_in_words",
    "parse_bangla_words",
    "taka_in_words",
    "to_bangla_digits",
    "to_bangla_words",
]
__version__ = "0.5.0"

_ONES = [
    "শূন্য", "এক", "দুই", "তিন", "চার", "পাঁচ", "ছয়", "সাত", "আট", "নয়",
    "দশ", "এগারো", "বারো", "তেরো", "চৌদ্দ", "পনেরো", "ষোলো", "সতেরো",
    "আঠারো", "ঊনিশ", "বিশ", "একুশ", "বাইশ", "তেইশ", "চব্বিশ", "পঁচিশ",
    "ছাব্বিশ", "সাতাশ", "আটাশ", "ঊনত্রিশ", "ত্রিশ", "একত্রিশ", "বত্রিশ",
    "তেত্রিশ", "চৌত্রিশ", "পঁয়ত্রিশ", "ছত্রিশ", "সাঁইত্রিশ", "আটত্রিশ",
    "ঊনচল্লিশ", "চল্লিশ", "একচল্লিশ", "বিয়াল্লিশ", "তেতাল্লিশ", "চুয়াল্লিশ",
    "পঁয়তাল্লিশ", "ছেচল্লিশ", "সাতচল্লিশ", "আটচল্লিশ", "ঊনপঞ্চাশ", "পঞ্চাশ",
    "একান্ন", "বাহান্ন", "তিপ্পান্ন", "চুয়ান্ন", "পঞ্চান্ন", "ছাপ্পান্ন",
    "সাতান্ন", "আটান্ন", "ঊনষাট", "ষাট", "একষট্টি", "বাষট্টি", "তেষট্টি",
    "চৌষট্টি", "পঁয়ষট্টি", "ছেষট্টি", "সাতষট্টি", "আটষট্টি", "ঊনসত্তর",
    "সত্তর", "একাত্তর", "বাহাত্তর", "তিয়াত্তর", "চুয়াত্তর", "পঁচাত্তর",
    "ছিয়াত্তর", "সাতাত্তর", "আটাত্তর", "ঊনআশি", "আশি", "একাশি", "বিরাশি",
    "তিরাশি", "চুরাশি", "পঁচাশি", "ছিয়াশি", "সাতাশি", "আটাশি", "ঊননব্বই",
    "নব্বই", "একানব্বই", "বিরানব্বই", "তিরানব্বই", "চুরানব্বই", "পঁচানব্বই",
    "ছিয়ানব্বই", "সাতানব্বই", "আটানব্বই", "নিরানব্বই",
]

_BANGLA_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
_ENGLISH_DIGITS = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")

# (value, word) in descending order, South Asian grouping:
# crore = 10^7, lakh = 10^5, thousand = 10^3, hundred = 10^2.
_SCALES = [
    (10_000_000, "কোটি"),
    (100_000, "লক্ষ"),
    (1_000, "হাজার"),
    (100, "শত"),
]


def _words_below_crore(number: int) -> str:
    parts: list[str] = []
    for value, word in _SCALES[1:]:
        quotient, number = divmod(number, value)
        if quotient:
            parts.append(f"{_ONES[quotient]} {word}")
    if number:
        parts.append(_ONES[number])
    return " ".join(parts)


def to_bangla_words(number: int) -> str:
    """Return ``number`` in Bangla words using lakh/crore grouping.

    >>> to_bangla_words(0)
    'শূন্য'
    >>> to_bangla_words(1234)
    'এক হাজার দুই শত চৌত্রিশ'
    >>> to_bangla_words(150000)
    'এক লক্ষ পঞ্চাশ হাজার'
    >>> to_bangla_words(-5)
    'ঋণাত্মক পাঁচ'
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("to_bangla_words() expects an int")
    if number < 0:
        return f"ঋণাত্মক {to_bangla_words(-number)}"
    if number < 100:
        return _ONES[number]
    crore, rest = divmod(number, 10_000_000)
    parts: list[str] = []
    if crore:
        # Recurse so amounts above 99 crore still read naturally,
        # e.g. 123 crore -> "এক শত তেইশ কোটি".
        parts.append(f"{to_bangla_words(crore)} কোটি")
    if rest:
        parts.append(_words_below_crore(rest))
    return " ".join(parts)


def to_bangla_digits(value: int | str) -> str:
    """Convert English digits in ``value`` to Bangla digits.

    >>> to_bangla_digits(2026)
    '২০২৬'
    >>> to_bangla_digits("Room 404")
    'Room ৪০৪'
    """
    return str(value).translate(_BANGLA_DIGITS)


def taka_in_words(amount: int | float | str) -> str:
    """Return a taka amount in words, as written on cheques/invoices.

    Accepts English or Bangla digits. Poisha (fractional part) is
    included when present.

    >>> taka_in_words(1500)
    'এক হাজার পাঁচ শত টাকা মাত্র'
    >>> taka_in_words("১২৫০.৫০")
    'এক হাজার দুই শত পঞ্চাশ টাকা পঞ্চাশ পয়সা মাত্র'
    """
    text = str(amount).strip().translate(_ENGLISH_DIGITS).replace(",", "")
    if "e" in text or "E" in text:  # float like 1e+20
        from decimal import Decimal, InvalidOperation

        try:
            text = format(Decimal(text), "f")
        except InvalidOperation:
            raise ValueError(f"invalid taka amount: {amount!r}") from None
    if text.startswith("-"):
        raise ValueError("taka amount cannot be negative")
    text = text.removeprefix("+")
    taka_text, dot, poisha_text = text.partition(".")
    if taka_text == "" and poisha_text.isdigit():
        taka_text = "0"  # ".50" is fifty poisha
    if not taka_text.isdigit():
        raise ValueError(f"invalid taka amount: {amount!r}")
    poisha = 0
    if dot:
        if not poisha_text.isdigit() or len(poisha_text) > 2:
            raise ValueError(f"invalid poisha in amount: {amount!r}")
        poisha = int(poisha_text.ljust(2, "0"))
    words = f"{to_bangla_words(int(taka_text))} টাকা"
    if poisha:
        words += f" {to_bangla_words(poisha)} পয়সা"
    return f"{words} মাত্র"


_ORDINALS = {
    1: "প্রথম", 2: "দ্বিতীয়", 3: "তৃতীয়", 4: "চতুর্থ", 5: "পঞ্চম",
    6: "ষষ্ঠ", 7: "সপ্তম", 8: "অষ্টম", 9: "নবম", 10: "দশম",
    11: "একাদশ", 12: "দ্বাদশ", 13: "ত্রয়োদশ", 14: "চতুর্দশ",
    15: "পঞ্চদশ", 16: "ষোড়শ", 17: "সপ্তদশ", 18: "অষ্টাদশ",
    19: "ঊনবিংশ", 20: "বিংশ",
}


def ordinal_in_words(number: int) -> str:
    """Return an ordinal number in Bangla words.

    >>> ordinal_in_words(1)
    'প্রথম'
    >>> ordinal_in_words(3)
    'তৃতীয়'
    >>> ordinal_in_words(25)
    'পঁচিশতম'
    """
    if isinstance(number, bool) or not isinstance(number, int):
        raise TypeError("ordinal_in_words() expects an int")
    if number <= 0:
        raise ValueError("ordinal number must be positive")
    if number in _ORDINALS:
        return _ORDINALS[number]
    round_ordinals = {100: "শততম", 1000: "সহস্রতম",
                      100000: "লক্ষতম", 10000000: "কোটিতম"}
    if number in round_ordinals:
        return round_ordinals[number]
    return f"{to_bangla_words(number)}তম"


def decimal_in_words(value: int | float | str) -> str:
    """Return a decimal number in Bangla words, digit by digit
    after the decimal point, as read aloud in class.

    >>> decimal_in_words("12.34")
    'বারো দশমিক তিন চার'
    >>> decimal_in_words("০.৫")
    'শূন্য দশমিক পাঁচ'
    """
    text = str(value).strip().translate(_ENGLISH_DIGITS)
    if "e" in text or "E" in text:  # float like 1e+16
        from decimal import Decimal, InvalidOperation

        try:
            text = format(Decimal(text), "f")
        except InvalidOperation:
            raise ValueError(f"invalid decimal number: {value!r}") from None
    sign = ""
    if text.startswith("-"):
        sign, text = "ঋণাত্মক ", text[1:]
    text = text.removeprefix("+")
    whole, dot, fraction = text.partition(".")
    if whole == "" and fraction.isdigit():
        whole = "0"  # ".5" reads as শূন্য দশমিক পাঁচ
    if not whole.isdigit() or (dot and fraction and not fraction.isdigit()):
        raise ValueError(f"invalid decimal number: {value!r}")
    if dot and not fraction:
        dot = ""  # "12." is just বারো
    words = to_bangla_words(int(whole))
    if dot:
        digits = " ".join(_ONES[int(d)] for d in fraction)
        words = f"{words} দশমিক {digits}"
    return f"{sign}{words}"

def from_bangla_digits(text: str) -> str:
    """Convert Bangla digits in ``text`` to English digits.

    >>> from_bangla_digits("সাল ২০২৬")
    'সাল 2026'
    """
    return str(text).translate(_ENGLISH_DIGITS)


_WORD_VALUES = {word: value for value, word in enumerate(_ONES) if value}
_SCALE_VALUES = {word: value for value, word in _SCALES}
# লাখ is the spelling most people actually write for lakh.
_SCALE_VALUES["লাখ"] = 100_000


def parse_bangla_words(text: str) -> int:
    """Parse Bangla number words back into an integer.

    >>> parse_bangla_words("এক লক্ষ পঞ্চাশ হাজার")
    150000
    >>> parse_bangla_words("এক লাখ পঞ্চাশ হাজার")
    150000
    >>> parse_bangla_words("এক হাজার দুই শত চৌত্রিশ")
    1234
    >>> parse_bangla_words("এক শত তেইশ কোটি")
    1230000000
    >>> parse_bangla_words("এক কোটি কোটি")
    100000000000000
    """
    words = str(text).strip().split()
    if not words:
        raise ValueError("empty number words")
    sign = 1
    if words[0] == "ঋণাত্মক":
        sign, words = -1, words[1:]
        if not words:
            raise ValueError("ঋণাত্মক with no number after it")
    if words == ["শূন্য"]:
        return 0
    total = 0      # completed crore groups
    segment = 0    # accumulated below-crore part of the current group
    current = 0    # last plain number word, not yet scaled
    last_scale = None  # scales must descend within a group
    for word in words:
        if word in _WORD_VALUES:
            if current:
                raise ValueError(f"unexpected number word: {word!r}")
            current = _WORD_VALUES[word]
        elif word in _SCALE_VALUES:
            scale = _SCALE_VALUES[word]
            if scale == 10_000_000:
                # কোটি multiplies everything accumulated so far, which
                # is how to_bangla_words() builds very large numbers:
                # "দুই কোটি তিন কোটি" is (2 crore + 3) crore, and
                # "এক কোটি কোটি" is 10**14, not 2 crore.
                base = total + segment + current
                total = (base or 1) * scale
                segment = current = 0
                last_scale = None
            else:
                if last_scale is not None and scale >= last_scale:
                    raise ValueError(f"scale out of order: {word!r}")
                segment += (current or 1) * scale
                current = 0
                last_scale = scale
        else:
            raise ValueError(f"unknown Bangla number word: {word!r}")
    return sign * (total + segment + current)


def main(argv: list[str] | None = None) -> int:
    """Command-line interface: ``bangla-number-words 150000``."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        prog="bangla-number-words",
        description="Convert numbers to Bangla words and Bangla digits.",
    )
    parser.add_argument(
        "number",
        help="number to convert, e.g. 150000 "
             "(with --parse: Bangla words, e.g. 'এক লক্ষ')",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--taka", action="store_true",
        help="format as a taka amount in words (for invoices/cheques)",
    )
    mode.add_argument(
        "--ordinal", action="store_true",
        help="format as an ordinal number in words (প্রথম, দ্বিতীয়, ...)",
    )
    mode.add_argument(
        "--decimal", action="store_true",
        help="format as a decimal number in words",
    )
    mode.add_argument(
        "--digits", action="store_true",
        help="only convert English digits to Bangla digits",
    )
    mode.add_argument(
        "--parse", action="store_true",
        help="parse Bangla number words back into an integer",
    )
    parser.add_argument(
        "--version", action="version",
        version=f"bangla-number-words {__version__}",
    )
    args = parser.parse_args(argv)
    try:
        if args.taka:
            print(taka_in_words(args.number))
        elif args.ordinal:
            print(ordinal_in_words(int(args.number)))
        elif args.decimal:
            print(decimal_in_words(args.number))
        elif args.digits:
            print(to_bangla_digits(args.number))
        elif args.parse:
            print(parse_bangla_words(args.number))
        else:
            print(to_bangla_words(int(args.number)))
    except (TypeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
