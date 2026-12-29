# bangla-number-words

[![Tests](https://github.com/albashar12/bangla-number-words/actions/workflows/tests.yml/badge.svg)](https://github.com/albashar12/bangla-number-words/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

সংখ্যাকে বাংলা কথায় রূপান্তর করুন — লক্ষ/কোটি পদ্ধতিতে, যেভাবে আমরা
আসলে বলি। Convert numbers to Bangla words using the lakh/crore
system, plus Bangla digits and taka amounts in words for invoices
and cheques.

No dependencies. Python 3.9+.

## Why

Most number-to-words libraries use the Western thousand/million
system. In Bangladesh and West Bengal, amounts are spoken and
written in lakh and crore — `150000` is "এক লক্ষ পঞ্চাশ হাজার",
not "one hundred fifty thousand". This library does it the local
way, in Bangla script.

## Install

From source:

```bash
git clone https://github.com/albashar12/bangla-number-words.git
cd bangla-number-words
pip install .
```

## Usage

```python
from bangla_number_words import taka_in_words, to_bangla_digits, to_bangla_words

to_bangla_words(1234)        # 'এক হাজার দুই শত চৌত্রিশ'
to_bangla_words(150000)      # 'এক লক্ষ পঞ্চাশ হাজার'
to_bangla_words(10000000)    # 'এক কোটি'

to_bangla_digits(2026)       # '২০২৬'
to_bangla_digits("Room 404") # 'Room ৪০৪'

taka_in_words(1500)          # 'এক হাজার পাঁচ শত টাকা মাত্র'
taka_in_words("১২৫০.৫০")     # 'এক হাজার দুই শত পঞ্চাশ টাকা পঞ্চাশ পয়সা মাত্র'

from bangla_number_words import decimal_in_words, ordinal_in_words

ordinal_in_words(3)          # 'তৃতীয়'
decimal_in_words("12.34")    # 'বারো দশমিক তিন চার'

from bangla_number_words import from_bangla_digits, parse_bangla_words

parse_bangla_words("এক লক্ষ পঞ্চাশ হাজার")  # 150000
parse_bangla_words("এক লাখ পঞ্চাশ হাজার")    # 150000 (লাখ spelling works too)
parse_bangla_words("এক শত তেইশ কোটি")      # 1230000000
from_bangla_digits("সাল ২০২৬")            # 'সাল 2026'
```

## Command line

```bash
bangla-number-words 150000
# এক লক্ষ পঞ্চাশ হাজার

bangla-number-words --taka 1500
# এক হাজার পাঁচ শত টাকা মাত্র

bangla-number-words --digits 2026
# ২০২৬

bangla-number-words --parse 'এক লক্ষ পঞ্চাশ হাজার'
# 150000
```

## Development

```bash
pip install -e . pytest
pytest
```

## Roadmap

- [x] Ordinal numbers (প্রথম, দ্বিতীয়, তৃতীয়…)
- [x] Decimal numbers in words
- [ ] JavaScript/TypeScript port

Ideas and corrections are welcome — Bangla number words have
regional spelling variations, so if a word looks wrong in your
region, please open an issue.

## License

MIT — see [LICENSE](LICENSE).
