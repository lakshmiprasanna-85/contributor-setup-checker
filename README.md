# Contributor Setup Checker

A small Python tool that helps new contributors see whether Git, Python and Node.js are available on their PATH.

## Run

Install Python 3, then open a terminal in this folder.

```sh
python setup_checker.py
python setup_checker.py --json
python -m unittest -v
```

On systems where Python is named `python3`, use that command instead. The checker looks for the `python` command specifically, so it may report missing even when `python3` is available.

Example output

```text
git: git version 2.45.0
python: Python 3.12.0
node: missing
Install missing tools only if your project requires them.
```

The checker reads version information locally. It does not install anything or change your system. Check your project's README for required tools and versions. Node.js is optional for projects that do not use it.
