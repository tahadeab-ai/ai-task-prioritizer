# Contributing to AI Task Prioritizer

1. Create a branch for a focused change and explain the problem it addresses.
2. Run the project checks from the repository root before opening a pull request:

```sh
python -m unittest discover -s tests -p 'test_*.py'
```

3. In the pull request, list the checks you ran and any limitations. For scoring changes, test with a fixed date. For CLI or persistence changes, use a temporary tasks file so tests do not modify real tasks.
4. Use invented data in examples and tests. Do not commit personal records, API keys, or local output files. Credit any material taken from another project and include its source and terms.
