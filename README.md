<p align="center">
  <a href="https://zaidsuhail82.github.io/the-ai-engineering-course/"><img src="docs/assets/banner.jpg" alt="The AI Engineering Course. 33 free lessons. Build 5 real AI apps, and build your CV." width="100%"></a>
</p>

<p align="center">
  <a href="https://zaidsuhail82.github.io/the-ai-engineering-course/"><img src="https://img.shields.io/badge/COURSE_WEBSITE-OPEN-F1AB07?style=for-the-badge&labelColor=000000" alt="Course website"></a>
  <img src="https://img.shields.io/badge/LESSONS-33-F1AB07?style=for-the-badge&labelColor=000000" alt="33 lessons">
  <img src="https://img.shields.io/badge/UNITS-7-F1AB07?style=for-the-badge&labelColor=000000" alt="7 units">
  <img src="https://img.shields.io/badge/PRICE-FREE-F1AB07?style=for-the-badge&labelColor=000000" alt="Free">
  <img src="https://img.shields.io/badge/PYTHON-3.10%2B-24434A?style=for-the-badge&labelColor=000000" alt="Python 3.10 or newer">
</p>

Learn to build AI apps the way engineers do at work. You'll build **five real AI apps**, test them and keep them running. Then you'll build **your own AI product**. Every lesson ends with one line to add to your CV.

33 lessons in 7 units, about 25 minutes each, with a new lesson every week. Free on YouTube, from **Scientifically Explained**, with all the code here.

**[Open the course website](https://zaidsuhail82.github.io/the-ai-engineering-course/)** for the full outline, how every lesson works and how to get started.

## Start here

| | |
|---|---|
| **Lesson 0.1: What AI Engineers Actually Do** | [Code](lesson-0.1) &nbsp;&#124;&nbsp; [Cheat sheet](lesson-0.1/CHEATSHEET.md) &nbsp;&#124;&nbsp; [On the website](https://zaidsuhail82.github.io/the-ai-engineering-course/#lesson-0-1) |

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.1
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m triage "I was charged twice"   # Send to: billing
pytest                                   # 5 passed
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1`. The [lesson README](lesson-0.1) has every step.

## The whole course

| Unit | | What you build |
|---|---|---|
| ![](https://img.shields.io/badge/UNIT-0-42484F?style=for-the-badge&labelColor=000000) | **Before We Build** | What AI engineers actually do, how an AI model works, and your first call to a real model |
| ![](https://img.shields.io/badge/UNIT-1-1F6D6D?style=for-the-badge&labelColor=000000) | **The Extractor** | An app that reads messy emails and invoices, and pulls out clean data |
| ![](https://img.shields.io/badge/UNIT-2-2D4876?style=for-the-badge&labelColor=000000) | **Ask the Documents** | A chat app that answers questions from your own PDFs, and shows the page where it found each answer |
| ![](https://img.shields.io/badge/UNIT-3-3E6C46?style=for-the-badge&labelColor=000000) | **The Agent** | An assistant that uses tools, like web search and files, to finish a task step by step |
| ![](https://img.shields.io/badge/UNIT-4-B26238?style=for-the-badge&labelColor=000000) | **Small Model, Big Saving** | Swap a big, expensive model for a small one that does the same job for much less money |
| ![](https://img.shields.io/badge/UNIT-5-923A3E?style=for-the-badge&labelColor=000000) | **Ready for Real Users** | Get your app ready for real users: fast, safe, and easy to fix when something breaks |
| ![](https://img.shields.io/badge/UNIT-6-613E74?style=for-the-badge&labelColor=000000) | **Your Own Product** | Your own AI product, from the idea to the launch |

## Lessons

| Lesson | Title | Status | Code |
|---|---|---|---|
| 0.1 | What AI Engineers Actually Do | **Out now** | [lesson-0.1](lesson-0.1) |
| 0.2 | How an AI Model Works, Without the Math | Next | |
| 0.3 | Your First Call to an AI Model | Coming soon | |

New lessons are added here as they come out, one a week.

## How every lesson works

1. **The problem.** The kind of problem a company actually has.
2. **The idea.** You see how it works in animation before you write any code.
3. **Code it.** We code it together, line by line. Type along.
4. **Break and fix.** We break it on purpose, find the bug and fix it.
5. **Homework.** One small change you make on your own. The answer comes at the start of the next lesson.

Every lesson ends with one line for your CV and the name of the next lesson.

## Follow a lesson step by step

Each lesson has its own folder, and every step of a lesson has its own branch. Check out a branch to see the code at that point in the video:

```bash
git checkout 0.1-s04    # Lesson 0.1, step 4
git checkout main       # back to the finished code
```

| Branch | Lesson 0.1 step |
|---|---|
| [`0.1-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s01/lesson-0.1) | Project files: pinned requirements, pyproject, package folder |
| [`0.1-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s02/lesson-0.1) | Context: categories, fallback and build_context |
| [`0.1-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s03/lesson-0.1) | Model: a stand-in model and call_model |
| [`0.1-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s04/lesson-0.1) | Check, action and measure: passes_checks, log and run |
| [`0.1-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s05/lesson-0.1) | Run it from the terminal |
| [`0.1-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s06/lesson-0.1) | Tests (one fails: the messy answer) |
| [`0.1-s07`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s07/lesson-0.1) | Fix: clean the model answer before checking it |
| [`0.1-s08`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/0.1-s08/lesson-0.1) | README |

## Stuck?

Post your error in the comments under the lesson's video, and say which step you're on.
