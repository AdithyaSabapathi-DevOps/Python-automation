# Python for Automation & DevOps: Learning Tracker

A 20-week tracker for learning Python automation and DevOps tooling, from basics through a production-ready capstone. It's a single Excel workbook: set your start date, work through the weeks, and the dashboard shows your progress.

## What's inside

The track is split into six phases:

| Phase | Weeks | Focus |
|---|---|---|
| 1. Python Foundations | 1-3 | Setup, syntax, functions, files, errors, logging |
| 2. Automation Essentials | 4-6 | pathlib, subprocess, CLIs, config, regex, REST APIs, secrets |
| 3. Intermediate Python | 7-9 | Dataclasses, type hints, decorators, concurrency, asyncio, pytest |
| 4. DevOps Tooling | 10-13 | GitHub API, AWS with boto3, SSH, Docker SDK, Kubernetes, Ansible, Terraform, CI, Prometheus |
| 5. Reliability & Observability | 14-16 | Retries, idempotency, structured logs, metrics, alerts, graceful shutdown |
| 6. Production & Capstone | 17-20 | Packaging, containers, FastAPI, security, capstone, portfolio |

## Tabs

- **Overview:** your name, mentor, start date, goal, and legend. Change the start date and all week dates update.
- **Dashboard:** progress per week for tasks and reading, plus KPIs for blocked tasks, labs done, learning goals, and projects.
- **Weekly Plan:** the 20 weeks, with focus, goals, the explain-it-back topic, dates, and a week status.
- **Task Tracker:** 53 tasks, each with a "done when" check, status, dates, and an evidence link.
- **Projects:** six portfolio projects, each due in a specific week.
- **Reading Tracker:** 50 resources, marked Must or Deeper. Add a one-line takeaway for each.
- **Break-Fix Labs:** 12 deliberate failures to break, recover and write up.
- **Learning Goals:** 16 skills to be able to demonstrate without AI.
- **Cheat Sheet:** everyday commands for Python, uv, gh, Docker, kubectl, boto3 and tenacity.
- **Rules:** working rules and automation habits.

## Getting started

1. Open the workbook and go to **Overview**.
2. Go to **Task Tracker** and replace the example row (T1.1) with your own evidence link, or clear it.
3. Each day, update the status of the tasks you worked on.
4. On Fridays, demo what you built, deliver the 20-minute explain-it-back, and update the week's status in **Weekly Plan**.

## How to update

Only the yellow cells are inputs. Everything else is calculated.

- **Status** uses a dropdown: Not started, In progress, Done, or Blocked. Done turns green, In progress yellow, and Blocked red.
- **Dates** are entered as Started and Completed in the Task Tracker. The week dates are filled in automatically.
- **Evidence links** should point to the commit, PR, or repo where you did the work.
- **Learning Goals** can be marked Not yet, Getting there, or Confident.

## Working rules

- Everything changes through Git: no manual edits to systems that scripts manage.
- Every destructive script supports a `--dry-run` flag.
- Scripts should be idempotent, meaning safe to run twice.
- Never use `shell=True` with user input.
- Pin dependency versions.
- Keep secrets out of Git. Use environment variables or a secrets manager.
- Give each script only the permissions it needs.
- Keep one break-fix lab per week with no AI, using only the docs and man pages.

## Tips

- Keep each project in its own Git repo from the start. Your commit history becomes your portfolio.
- Read the Must resources before you ask AI for help.
- Automate a task you already do by hand at work. Real problems teach faster than exercises.
- Write a README for every project: what it does, how to run it, and one thing you would improve.
