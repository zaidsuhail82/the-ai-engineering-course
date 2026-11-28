<p align="center">
  <a href="https://zaidsuhail82.github.io/the-ai-engineering-course/"><img src="docs/assets/banner.jpg" alt="The AI Engineering Course by Zaid Suhail. 33 free lessons. Build 5 real AI apps, and build your CV." width="100%"></a>
</p>

<p align="center">
  <a href="https://zaidsuhail82.github.io/the-ai-engineering-course/"><img src="https://img.shields.io/badge/OPEN_THE_COURSE_WEBSITE-F1AB07?style=for-the-badge" alt="Open the course website" height="44"></a>
</p>

<p align="center">
  <a href="https://youtu.be/pILvtIcMGJc"><img src="https://img.shields.io/badge/WATCH_START_HERE-E1251B?style=for-the-badge&logo=youtube&logoColor=white" alt="Watch Start Here on YouTube"></a>
  <a href="https://www.linkedin.com/in/zaidsuhail"><img src="https://img.shields.io/badge/ZAID_SUHAIL-LINKEDIN-0A66C2?style=for-the-badge&labelColor=000000" alt="Zaid Suhail on LinkedIn"></a>
  <a href="https://www.youtube.com/@scientificallyexplained"><img src="https://img.shields.io/badge/SCIENTIFICALLY_EXPLAINED-YOUTUBE-E1251B?style=for-the-badge&labelColor=000000" alt="Scientifically Explained on YouTube"></a>
</p>

<p align="center">
  <b>Made by <a href="https://www.linkedin.com/in/zaidsuhail">Zaid Suhail</a></b>, Applied AI Engineer, London
</p>

Learn to build AI apps the way engineers do at work. You'll build **five real AI apps**, test them and keep them running. Then you'll build **your own AI product**. Every lesson ends with one line to add to your CV.

33 lessons in 7 units, about 25 minutes each, with a new lesson every week. Free on YouTube, with all the code here.

## Start here

1. **Watch [Start Here: The Whole AI Engineering Course Explained](https://youtu.be/pILvtIcMGJc)** (5:40). The whole plan in under six minutes.
2. **Then [Lesson 0.1: What AI Engineers Actually Do](https://youtu.be/cFhFnZ9oc0o)** (out 6 Dec). [Code](lesson-0.1) &nbsp;&#124;&nbsp; [Cheat sheet](lesson-0.1/CHEATSHEET.md) &nbsp;&#124;&nbsp; [Lesson page](https://zaidsuhail82.github.io/the-ai-engineering-course/#lesson-0-1)

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.1
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m triage "I was charged twice"   # Send to: billing
pytest                                   # 5 passed
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1`. The [lesson README](lesson-0.1) has every step.

## All lessons, unit by unit

| | Lesson | Video | Code |
|---|---|---|---|
| **00** | **Start Here: The Whole AI Engineering Course Explained** | [Watch](https://youtu.be/pILvtIcMGJc) | |
| ![](https://img.shields.io/badge/UNIT_0-BEFORE_WE_BUILD-42484F?style=flat-square&labelColor=000000) | | | |
| 0.1 | What AI Engineers Actually Do | [Watch](https://youtu.be/cFhFnZ9oc0o) (out 6 Dec) | [lesson-0.1](lesson-0.1), [cheat sheet](lesson-0.1/CHEATSHEET.md) |
| 0.2 | How an AI Model Works, Without the Math | Next | |
| 0.3 | Your First Call to an AI Model | Coming soon | |
| ![](https://img.shields.io/badge/UNIT_1-THE_EXTRACTOR-1F6D6D?style=flat-square&labelColor=000000) | An app that reads messy emails and invoices, and pulls out clean data | | |
| ![](https://img.shields.io/badge/UNIT_2-ASK_THE_DOCUMENTS-2D4876?style=flat-square&labelColor=000000) | A chat app that answers questions from your own PDFs, and shows the page where it found each answer | | |
| ![](https://img.shields.io/badge/UNIT_3-THE_AGENT-3E6C46?style=flat-square&labelColor=000000) | An assistant that uses tools, like web search and files, to finish a task step by step | | |
| ![](https://img.shields.io/badge/UNIT_4-SMALL_MODEL%2C_BIG_SAVING-B26238?style=flat-square&labelColor=000000) | Swap a big, expensive model for a small one that does the same job for much less money | | |
| ![](https://img.shields.io/badge/UNIT_5-READY_FOR_REAL_USERS-923A3E?style=flat-square&labelColor=000000) | Get your app ready for real users: fast, safe, and easy to fix when something breaks | | |
| ![](https://img.shields.io/badge/UNIT_6-YOUR_OWN_PRODUCT-613E74?style=flat-square&labelColor=000000) | Your own AI product, from the idea to the launch | | |

New lessons are added under their unit as they come out, one a week.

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

## Made by Zaid Suhail

I'm Zaid, an Applied AI Engineer at Polygon Technology in London, where I build RAG systems. Before that I built and deployed machine learning models for computer vision, forecasting and fault detection, after starting out in embedded systems. I've run the science channel [Scientifically Explained](https://www.youtube.com/@scientificallyexplained) on YouTube since 2016.

- MSc Applied AI, Distinction, London South Bank University
- Google Cloud Certified Professional Machine Learning Engineer
- MSc Electrical Engineering, NUST
- BSc (Hons) Electrical Engineering, Lancaster University

If you're hiring for AI engineering, or want to talk about this course, message me on [LinkedIn](https://www.linkedin.com/in/zaidsuhail).

## Stuck?

Post your error in the comments under the lesson's video, and say which step you're on.
