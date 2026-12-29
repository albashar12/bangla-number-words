# Changelog

## 0.5.0 — 2026-12-29

- Fixed `parse_bangla_words()` for nested-crore amounts:
  "এক কোটি কোটি" now parses to 100000000000000 (10**14) instead of
  20000000, so `parse_bangla_words(to_bangla_words(n))` round-trips
  at any size. কোটি multiplies everything accumulated before it,
  matching how `to_bangla_words()` builds large numbers.
- `parse_bangla_words("ঋণাত্মক শূন্য")` returns 0 instead of raising.
- `taka_in_words()` and `decimal_in_words()` accept ".50"/".5", a
  leading "+", "12.", and exponent-form floats such as 1e16.
- `ordinal_in_words()` uses the standard round forms: শততম (100),
  সহস্রতম (1000), লক্ষতম, কোটিতম.
- CLI: `--parse` parses Bangla words back to an integer
  (`bangla-number-words --parse 'এক লক্ষ'`); mode flags
  (--taka/--ordinal/--decimal/--digits/--parse) are now mutually
  exclusive instead of silently ignoring all but the first.

## 0.4.0 — 2026-12-26

- Fixed `parse_bangla_words()` for amounts of 100 crore and above:
  "এক শত তেইশ কোটি" now parses to 1230000000 (it returned
  230000100 before), so `parse_bangla_words(to_bangla_words(n))`
  round-trips for large amounts too.
- `parse_bangla_words()` also accepts লাখ, the spelling most
  people write, alongside formal লক্ষ.
- `parse_bangla_words()` rejects malformed input it used to
  silently misread ("এক এক", "হাজার লক্ষ", bare "ঋণাত্মক").
- CLI: `--version` flag.

## 0.3.0 — 2026-12-22

- `parse_bangla_words()` — parse Bangla number words back to an integer.
- `from_bangla_digits()` — Bangla digits to English digits.
- README badges and more examples.

## 0.2.0 — 2026-12-22

- `ordinal_in_words()` — ordinal numbers in Bangla words.
- `decimal_in_words()` — decimal numbers read digit by digit.
- CLI: `--ordinal` and `--decimal` flags.

## 0.1.0 — 2026-12-22

- First release.
- `to_bangla_words()` — numbers in Bangla words, lakh/crore grouping.
- `to_bangla_digits()` — English digits to Bangla digits.
- `taka_in_words()` — taka/poisha amounts in words for invoices.
- `bangla-number-words` command-line tool.
