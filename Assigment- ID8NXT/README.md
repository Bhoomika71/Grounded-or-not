# Grounded or not

A small, dependency-free checker for whether an AI answer's sentences are grounded in a reference text.

## Run

Requires Python 3.10 or newer. From this directory:

```powershell
python -m unittest discover -s tests
python src/cli.py --reference examples/reference.txt --answer examples/answer.txt
```

The CLI prints one JSON verdict per answer sentence. The default threshold is 0.75; change it with `--threshold`.

## Examples

The three authored cases are in [`examples/cases.json`](examples/cases.json): a supported claim, an unsupported claim, and an answer with one of each. The tests exercise all three.

## How it works and limits

The checker removes common English function words, then measures what fraction of distinct answer content words also occur in the reference. At 75% or more it says `SUPPORTED`; below that it says `NOT SUPPORTED`. It includes matching and missing words to make its reasoning inspectable.

This is a lexical heuristic, not a language understanding system. It can miss paraphrases ("30 days" versus "one month"), and can be fooled by negation or a sentence that repeats many policy words while changing a key detail. It also scores sentences independently and does not detect omitted required facts. I would next add a small, explicit contradiction/negation check and test it against paraphrases before considering a model-based judge.
