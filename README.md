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

![tests](https://github.com/zaidsuhail82/the-ai-engineering-course/actions/workflows/tests.yml/badge.svg)

Learn to build AI apps the way engineers do at work. You'll build **five real AI apps**, test them and put each one online. Then you'll build **your own AI product**. Every lesson ends with one line to add to your CV.

33 lessons in 7 units, about 25 minutes each, with new lessons out often, usually about two a week. Every app ends with a live link. Free on YouTube, with all the code here.

## Start here

1. **Watch [Start Here: The Whole AI Engineering Course Explained](https://youtu.be/pILvtIcMGJc)** (5:40). The whole plan in under six minutes.
2. **Then [Lesson 0.1: What AI Engineers Actually Do](https://youtu.be/GCpnOMZRUso)**. [Code](lesson-0.1) &nbsp;&#124;&nbsp; [Cheat sheet](lesson-0.1/CHEATSHEET.md) &nbsp;&#124;&nbsp; [Lesson page](https://zaidsuhail82.github.io/the-ai-engineering-course/#lesson-0-1)

```bash
git clone https://github.com/zaidsuhail82/the-ai-engineering-course
cd the-ai-engineering-course/lesson-0.1
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m triage "I was charged twice"   # Send to: billing
pytest                                   # 5 passed
```

On Windows, use `py -m venv .venv` and `.venv\Scripts\Activate.ps1`. The [lesson README](lesson-0.1) has every step.

## All 33 lessons, unit by unit

Every app ends with two lessons: **Make It Yours**, where you use your own data and get your own score, and **Ship It**, where your app goes live. In Unit 5 the apps join into one product.

| | Lesson | Video | Code |
|---|---|---|---|
| **00** | **Start Here: The Whole AI Engineering Course Explained** | [Watch](https://youtu.be/pILvtIcMGJc) | |
| ![](https://img.shields.io/badge/UNIT_0-BEFORE_WE_BUILD-42484F?style=flat-square&labelColor=000000) |  | | |
| 0.1 | What AI Engineers Actually Do | [Watch](https://youtu.be/GCpnOMZRUso) | [lesson-0.1](lesson-0.1), [cheat sheet](lesson-0.1/CHEATSHEET.md) |
| 0.2 | How an AI Model Works, Without the Math | [Watch](https://youtu.be/iT9j3pJbERY) | [lesson-0.2](lesson-0.2), [cheat sheet](lesson-0.2/CHEATSHEET.md) |
| 0.3 | Your First Call to an AI Model | [Watch](https://youtu.be/GST9qvhNojc) | [lesson-0.3](lesson-0.3), [cheat sheet](lesson-0.3/CHEATSHEET.md) |
| 0.4 | Git, GitHub and Tests on Every Push | [Watch](https://youtu.be/JmwCpEd04-w) | [lesson-0.4](lesson-0.4), [cheat sheet](lesson-0.4/CHEATSHEET.md) |
| ![](https://img.shields.io/badge/UNIT_1-THE_EXTRACTOR-1F6D6D?style=flat-square&labelColor=000000) | _Live on Hugging Face Spaces_ | | |
| 1.1 | Messy Text to Clean Data | [Watch](https://youtu.be/AaDpHjn_aZE) | [lesson-1.1](lesson-1.1), [cheat sheet](lesson-1.1/CHEATSHEET.md) |
| 1.2 | Schemas That Catch Bad Answers | Next |  |
| 1.3 | Reading PDFs and Scans | Coming soon |  |
| 1.4 | **Make It Yours:** Your Documents, Your Score | Coming soon |  |
| 1.5 | **Ship It:** A Live Demo Anyone Can Try | Coming soon |  |
| ![](https://img.shields.io/badge/UNIT_2-ASK_THE_DOCUMENTS-2D4876?style=flat-square&labelColor=000000) | _Live on Google Cloud Run_ | | |
| 2.1 | Embeddings: Meaning as Numbers | Coming soon |  |
| 2.2 | Chunks and a Vector Database | Coming soon |  |
| 2.3 | Finding the Right Page, and Citing It | Coming soon |  |
| 2.4 | **Make It Yours:** Test It for Truth | Coming soon |  |
| 2.5 | **Ship It:** Docker and the Cloud | Coming soon |  |
| ![](https://img.shields.io/badge/UNIT_3-THE_AGENT-3E6C46?style=flat-square&labelColor=000000) | _Live as an API_ | | |
| 3.1 | Tools: Letting a Model Use Your Code | Coming soon |  |
| 3.2 | The Agent Loop: Plan, Act, Check | Coming soon |  |
| 3.3 | Connecting Tools With MCP | Coming soon |  |
| 3.4 | **Make It Yours:** A Safe Agent for Your Task | Coming soon |  |
| 3.5 | **Ship It:** An Agent API | Coming soon |  |
| ![](https://img.shields.io/badge/UNIT_4-SMALL_MODEL%2C_BIG_SAVING-B26238?style=flat-square&labelColor=000000) | _Your own model, online_ | | |
| 4.1 | What Every Request Costs | Coming soon |  |
| 4.2 | Running an Open Model Yourself | Coming soon |  |
| 4.3 | Fine-Tuning a Small Model | Coming soon |  |
| 4.4 | **Make It Yours:** Same Quality, Less Money | Coming soon |  |
| 4.5 | **Ship It:** Serving Your Own Model | Coming soon |  |
| ![](https://img.shields.io/badge/UNIT_5-READY_FOR_REAL_USERS-923A3E?style=flat-square&labelColor=000000) | _One product on Vercel_ | | |
| 5.1 | **Ship It:** One Product, Your Apps Behind One Website | Coming soon |  |
| 5.2 | Users, Keys and Limits | Coming soon |  |
| 5.3 | Logs, Traces and Alerts | Coming soon |  |
| 5.4 | Attack Your Own App | Coming soon |  |
| 5.5 | When It Breaks | Coming soon |  |
| ![](https://img.shields.io/badge/UNIT_6-YOUR_OWN_PRODUCT-613E74?style=flat-square&labelColor=000000) | _Launched, with real users_ | | |
| 6.1 | From Problem to Plan | Coming soon |  |
| 6.2 | Build the First Version | Coming soon |  |
| 6.3 | Test It With Real Users | Coming soon |  |
| 6.4 | **Ship It:** Launch It and Tell the Story | Coming soon |  |

New lessons come out often, usually about two a week.

## How every lesson works

1. **The problem.** The kind of problem a company actually has.
2. **The idea.** You see how it works in animation before you write any code.
3. **Code it.** We code it together, line by line. Type along.
4. **Break and fix.** We break it on purpose, find the bug and fix it.
5. **Homework.** One small change you make on your own. The answer comes at the start of the next lesson.

Every lesson ends with one line for your CV and the name of the next lesson.

Every app ends with **Make It Yours** (your own data, your own score, so your version is different from everyone else's) and **Ship It** (a live link: Hugging Face Spaces, Docker and Google Cloud Run, an API with FastAPI, your own model in the cloud, and one product on Vercel).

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

Every later lesson has step branches too: `0.2-s01`, `0.3-s01`, `0.4-s01`, `1.1-s01` and so on. For Lesson 1.1:

| Branch | Lesson 1.1 step |
|---|---|
| [`1.1-s01`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s01/lesson-1.1) | Just ask for JSON (it crashes on the code fence) |
| [`1.1-s02`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s02/lesson-1.1) | Cut the fence off, and print the total (the same price can print twice) |
| [`1.1-s03`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s03/lesson-1.1) | Send a JSON Schema with the request |
| [`1.1-s04`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s04/lesson-1.1) | Every field can be null, and the app lists what's missing |
| [`1.1-s05`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s05/lesson-1.1) | The whole folder into one CSV |
| [`1.1-s06`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s06/lesson-1.1) | The tests (2 failed, 3 passed) |
| [`1.1-s07`](https://github.com/zaidsuhail82/the-ai-engineering-course/tree/1.1-s07/lesson-1.1) | A bad answer goes to a person, and the rest go on (5 passed) |

## Made by Zaid Suhail

I'm Zaid, an Applied AI Engineer at Polygon Technology in London, where I build RAG systems. Before that I built and deployed machine learning models for computer vision, forecasting and fault detection, after starting out in embedded systems. I've run the science channel [Scientifically Explained](https://www.youtube.com/@scientificallyexplained) on YouTube since 2016.

- MSc Applied AI, Distinction, London South Bank University
- Google Cloud Certified Professional Machine Learning Engineer
- MSc Electrical Engineering, NUST
- BSc (Hons) Electrical Engineering, Lancaster University

If you're hiring for AI engineering, or want to talk about this course, message me on [LinkedIn](https://www.linkedin.com/in/zaidsuhail).

## Stuck?

Post your error in the comments under the lesson's video, and say which step you're on.
