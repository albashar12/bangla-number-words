# Contributing

Thanks for helping improve bangla-number-words!

## Reporting a wrong word

Bangla number words have regional spelling variations. If a word
looks wrong to you, open an issue with:

- the number,
- what the library returns,
- what you expected, and where that spelling is used.

## Pull requests

1. Fork the repo and create a branch.
2. Make your change and add or update tests in `tests/`.
3. Run `pytest` and make sure everything passes.
4. Open a pull request describing the change.

## Development setup

```bash
git clone https://github.com/albashar12/bangla-number-words.git
cd bangla-number-words
pip install -e . pytest
pytest
```
