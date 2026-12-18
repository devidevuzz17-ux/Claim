# Claim Checker

A small Python command-line tool that compares claims in an answer with supplied reference text.

## Features

- Accepts reference text and an answer.
- Splits the answer into sentence-like claims.
- Gives each claim one of three labels: `Supported`, `Not Supported`, or `In Between`.
- Uses deterministic word matching; no paid API or third-party package is required.
- Includes three example cases and automated unit tests.

## Requirements

- Python 3.8 or newer
- No external Python packages

## Run the application

```bash
python checker.py
```

On some Windows installations, use `py checker.py`.

Enter the reference text and the answer when prompted.

## Run the examples

```bash
python examples.py
```

## Run the tests

```bash
python -m unittest -v
```

On some Windows installations, use `py -m unittest -v`.

## How the checker works

1. `normalize()` converts text to lowercase words and removes a small list of common words.
2. `split_claims()` separates the answer into sentence-like claims.
3. `classify_claim()` measures the proportion of distinct claim words also found in the reference:
   - 100% overlap: `Supported`
   - 50% or more, but less than 100%: `In Between`
   - Less than 50%: `Not Supported`
4. `check_answer()` applies the classifier to every claim.

## Important limitations

This project is a deterministic lexical-matching baseline, not a semantic fact-checker. Word overlap does not prove that a claim is true. In particular, this simple approach does not reliably understand negation, synonyms, paraphrases, contradictions, word relationships, or context. A claim can receive a high-overlap label while still being factually incorrect.

The verdicts should therefore be interpreted as matching labels relative to the supplied reference, not as authoritative truth judgments.

## Project files

- `checker.py` - main application and checking functions
- `examples.py` - three demonstration cases
- `test_checker.py` - automated tests
- `README.md` - setup, usage, design and limitations

## Future improvements

- Better sentence and claim extraction
- Negation and contradiction handling
- Synonym and semantic similarity support
- More test cases, including edge cases

## Author

Devi Sangeetha
