# Lesson 0.4 cheat sheet: Git, GitHub and Tests on Every Push

**The AI Engineering Course, Unit 0: Before We Build**

The app now has a full history in Git, a home on GitHub, and a computer that runs the tests on every push and every pull request. Nobody can push straight to main: every change goes through a pull request, and the tests must pass first.

## The words

- **Git:** a version control system, a tool that records every change to your project. It runs on your own computer and works without the internet.
- **Commit:** a saved snapshot of every file in the project, with a message, an author, a time and an ID.
- **Hash:** a commit's ID, a 40-character code made from its contents. The first 7 characters are usually enough.
- **Repository (repo):** a project that Git tracks. The history lives in the hidden `.git` folder. Never edit it by hand.
- **Untracked:** Git sees the file, but has never saved it.
- **`.gitignore`:** a file of patterns. Git ignores every file that matches. It only works on files Git isn't tracking yet, so write it before the first commit.
- **Staging area:** the list of changes that will go into the next commit. `git add` chooses, `git commit` seals.
- **Working tree:** your folder, as you see it.
- **Branch:** a separate line of work. A label that points at a commit and moves forward each time you commit. `main` is just the first branch.
- **Remote:** a copy of your repo on another computer, here on GitHub. `origin` is the usual name for it.
- **GitHub:** a website that stores Git repositories online. Git is the tool; GitHub is a place to keep Git repos.
- **Pull request:** a request to merge one branch into another, with the changed lines shown for review.
- **Merge commit:** the commit that joins a branch into main.
- **Fast-forward:** your branch had nothing new of its own, so Git just moves it forward.
- **Clone:** download a whole repo, with all its history. **Fork:** your own copy of someone else's repo on GitHub.
- **Conflict:** two branches changed the same line, and Git can't know which one you want.
- **Continuous integration (CI):** a computer runs the tests on every change.
- **GitHub Actions:** GitHub's CI. On public repos, its standard computers are free.
- **Workflow:** the file that describes the job, in `.github/workflows/`. **Runner:** the fresh computer that runs it.
- **YAML:** a text format for settings. Like Python, it uses indentation to show what belongs to what.
- **Ruleset:** a set of rules that GitHub enforces on branches.

## Set up Git once per computer

```bash
git --version                                     # any recent version works
git config --global user.name "Your Name"
git config --global user.email "you@example.com"  # or your GitHub no-reply address
git config --global init.defaultBranch main       # Git still says master unless you set this
```

## Your first repository

```bash
git init                         # this folder is now a repo
git status                       # the command you'll use most
git status --untracked-files=all # every single file, inside every folder
```

`.gitignore` for this project, written **before** the first commit:

```
.venv/
logs/
__pycache__/
*.egg-info/
```

Our `logs` folder holds every email the app has sorted, word for word. Pushed to a public repo, that's private customer data, made public. Since Python 3.13, `venv` puts its own ignore file inside `.venv`, but older Pythons don't, so the line stays.

```bash
git add .                        # stage every change, except what .gitignore skips
git commit -m "The email app from lesson 0.3"
git log                          # hash, author, time, message
git log --oneline                # one line per commit
git diff                         # what changed since the last commit
git restore src/triage/app.py    # put a file back the way it was in the last commit
```

`git restore` throws away changes you haven't committed. Commit often, and you can always get back.

## Put it on GitHub

On GitHub: **+**, **New repository**, a name, **Public**, no README, no .gitignore, no license (your folder already has them). Then:

```bash
git remote add origin https://github.com/YOUR-NAME/YOUR-REPO.git
git branch -M main
git push -u origin main          # after this, plain git push and git pull are enough
```

GitHub stopped accepting account passwords in the terminal on 13 August 2021. On Windows, Git Credential Manager opens your browser. On macOS or Linux, install GitHub CLI and run `gh auth login`, choosing HTTPS.

## Tests on every push

`.github/workflows/tests.yml`:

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

- `on`: every push to main, and every pull request, including each new push to one.
- `permissions`: the run's key to your repo can only read the code. Give any tool only what it needs.
- `uses`: run a ready-made action, pinned to a major version (`@v7`).
- `"3.13"` in quotes, so YAML reads it as text, not a number.
- This course's repo keeps each lesson in its own folder, so its workflow also has `defaults: run: working-directory: lesson-0.4`. Your project doesn't need that.

Badge, at the top of your README:

```
![tests](https://github.com/YOUR-NAME/YOUR-REPO/actions/workflows/tests.yml/badge.svg)
```

## Protect main

**Settings**, **Rules**, **Rulesets**, **New ruleset**, **New branch ruleset**. Name it, set **Enforcement status** to **Active**, add the default branch as the target, then tick:

- **Require a pull request before merging**
- **Require status checks to pass**, and add the check `test`

## The daily loop

```bash
git switch main
git pull                         # start from the newest main
git switch -c add-model-name     # a new branch for the change
# change the code, run ALL the tests
pytest
git add src tests
git commit -m "Log the model's name with every request"
git push -u origin add-model-name
# open the pull request on GitHub, wait for the check, merge, delete the branch
git switch main
git pull                         # download the new commits, and merge them
git branch -d add-model-name     # only deletes a branch whose work is merged
```

## The mistake, and the fix

The 0.3 homework: add the model's name to every log record. The first try put the new parameter third:

```python
def run(email, model, model_name, log_file=LOG_FILE):
```

Only `pytest -k model_name` was run: 1 passed. On GitHub, all the tests ran: **6 failed, 2 passed**, `TypeError: Object of type PosixPath is not JSON serializable`. The old tests pass the log file third, and third now meant model name, so a path landed in the record and JSON can't write a path (step `0.4-s04`).

The fix: the new parameter goes last, with a default, and new calls pass it by name (step `0.4-s05`):

```python
def run(email, model, log_file=LOG_FILE, model_name=None):
```

```python
print("Send to:", run(email, gemini_model, model_name=MODEL))
```

Run all the tests before you push. And CI catches the other classic too: a new file you forgot to `git add`.

## Conflicts

```
<<<<<<< HEAD
your version
=======
their version
>>>>>>> other-branch
```

Keep what's right, delete the three marker lines, then `git add` and `git commit`.

## Never commit a key

If a key ever reaches GitHub, treat it as stolen: delete it in Google AI Studio and make a new one. Deleting the file isn't enough, because it's still in the history.

## Follow the video step by step

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course
git checkout 0.4-s02             # step 2 of this lesson
git checkout main                # back to the finished code
```

| Branch | Step |
|---|---|
| `0.4-s01` | The lesson 0.3 app, with `.gitignore`, version 0.4.0 |
| `0.4-s02` | The workflow: tests on every push and pull request |
| `0.4-s03` | The tests badge in the README |
| `0.4-s04` | The homework, first try (the check fails: 6 failed, 2 passed) |
| `0.4-s05` | The fix: `model_name` last, passed by name (8 passed) |

## Homework

Our project says it supports Python 3.11 and newer, but GitHub only tests 3.13. Make the workflow test 3.11, 3.12 and 3.13. Look up **matrix** in GitHub's docs. The answer is at the start of Lesson 1.1.

## Your CV line

If you did this yourself, add under **skills**: *Git and GitHub, pull requests, and CI with GitHub Actions.* Put your repo's link on your CV: a real project with a history and green checks. In an interview, explain what happens after you push.

## Next lesson

Unit 1, Lesson 1.1: Messy Text to Clean Data.
