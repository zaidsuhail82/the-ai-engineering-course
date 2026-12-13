# Lesson 0.4: Git, GitHub and Tests on Every Push

Part of **The AI Engineering Course**, Unit 0: Before We Build.

The email app from Lesson 0.3, now with a full history in Git, a home on GitHub, and GitHub Actions
running the tests on every push and every pull request. The 0.3 homework (the model's name in every
log record) is added as a pull request, the way teams change code.

## You need

- Python 3.11 or newer.
- Git. Check with `git --version`.
  - Windows: install Git for Windows from https://git-scm.com/downloads/win (it includes Git Credential Manager).
  - macOS: run `git --version` once and accept the offer to install the Command Line Tools, or `brew install git`.
  - Linux: your package manager, for example `sudo apt install git`.
- A free GitHub account: https://github.com/signup
- A Gemini API key, only to run the app for real (Lesson 0.3). The tests need no key.

## Set up Git once per computer

    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"
    git config --global init.defaultBranch main

To keep your email private, use the no-reply address from GitHub's email settings
(https://github.com/settings/emails).

## Your project, step by step

    git init
    git status
    # write .gitignore (below) BEFORE the first commit
    git add .
    git commit -m "The email app from lesson 0.3"
    git log --oneline

`.gitignore` for this project:

    .venv/
    logs/
    __pycache__/
    *.egg-info/

On GitHub: **+**, **New repository**, a name, Public, no README, no .gitignore, no license. Then:

    git remote add origin https://github.com/YOUR-NAME/YOUR-REPO.git
    git branch -M main
    git push -u origin main

Signing in: on Windows, Git Credential Manager opens your browser. On macOS or Linux, install GitHub CLI
(https://cli.github.com) and run `gh auth login`, choosing HTTPS.

## Tests on every push

Save this as `.github/workflows/tests.yml` at the top of your repo, then add, commit and push it:

```yaml
name: tests

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt
      - run: pytest
```

This course's repo holds every lesson in its own folder, so its own workflow (at the top of the repo)
adds `defaults: run: working-directory: lesson-0.4`. Your project doesn't need that.

Badge for your README:

    ![tests](https://github.com/YOUR-NAME/YOUR-REPO/actions/workflows/tests.yml/badge.svg)

Then protect main: **Settings**, **Rules**, **Rulesets**, **New branch ruleset**. Set it to **Active**, target the default branch, and tick **Require a pull request before merging** and **Require status checks to pass** (add the check `test`).

A note on this course's own repo: the video turns the "Protect main" ruleset on and merges the homework through a pull request. After recording, the ruleset here was switched off again, so that new lessons can be added straight to main. In your own repo, keep it on.

## Run it

macOS or Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    export GEMINI_API_KEY="paste-your-key-here"
    python -m triage "I was charged twice this month"

Windows (PowerShell):

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    $env:GEMINI_API_KEY="paste-your-key-here"
    python -m triage "I was charged twice this month"

Never write the key into a file in this folder, and never commit it.

## Test it

    pytest

## Follow the video step by step

Every step is a branch of this course's repo:

| Branch | Step |
|---|---|
| [`0.4-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.4-s01/lesson-0.4) | The lesson 0.3 app, with `.gitignore`, version 0.4.0 |
| [`0.4-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.4-s02/.github/workflows) | The workflow: tests on every push and pull request |
| [`0.4-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.4-s03) | The tests badge in the README |
| [`0.4-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.4-s04/lesson-0.4) | The homework, first try (the check fails: 6 failed, 2 passed) |
| [`0.4-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.4-s05/lesson-0.4) | The fix: `model_name` last, passed by name (8 passed) |

## Files

- `src/triage/app.py`: the six parts; every log record now has the model's name
- `src/triage/gemini_model.py`: the real model
- `src/triage/usage.py`: token counts for one email
- `src/triage/__main__.py`: run it from the terminal
- `tests/test_app.py`: the tests (stand-in models only)
- `.gitignore`: what Git must never save
- `CHEATSHEET.md`: the whole lesson on one page
