# PassGuard

A Flask and Bootstrap 5 app for the CIS 2020 Python capstone. It checks fictional password samples against five rules and displays a rating and a checklist.

## Live site

[Open PassGuard on Render](https://passguard-cis2020.onrender.com)

## Run locally

Open a terminal in the `PassGuard` project folder. Install Python 3.10 or later if needed.

```bash
python -m venv .venv
```

Activate the environment with `source .venv/bin/activate` on macOS or Linux. In Windows PowerShell, use `.venv\Scripts\Activate.ps1`.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001) in your browser. Use Ctrl+C in the terminal to stop Flask.

## Pages and files

| URL | Template | Purpose |
| --- | --- | --- |
| `/` | `templates/index.html` | Home page and worked example |
| `/check` | `templates/password_checker.html` | Interactive form and Python result |
| `/guide` | `templates/password_tips.html` | Instructions and explanation |

The pages share `templates/base.html` for navigation and the footer. Bootstrap and the custom stylesheet are served from `static/`.

## What this project demonstrates

- Flask shows the form on GET and validates the submitted sample on POST.
- Python uses string methods, Boolean checks, and conditions to rate the sample. Jinja displays the rating and loops over the checklist.
- The app keeps the fictional sample in the request for scoring and displays only the results. It does not save or log the submitted value.

## Try it

Use these fictional samples. This score is a classroom exercise based on visible character patterns.

| Sample | Expected rating | Checks passed |
| --- | --- | --- |
| `abc` | Weak | 1 of 5 |
| `Ab12` | Fair | 3 of 5 |
| `DemoGarden!42` | Strong | 5 of 5 |

## Personal testing

I successfully tested PassGuard on my own PC.

## What I learned

This project helped me understand how Flask routes connect Python code to HTML pages and how conditional statements can be used to evaluate user input.

## AI assistance

Excerpts from my prompts

> Build three separate beginner-friendly Flask web applications for my CIS 2020 Python capstone.
>
> Rename page1.html to password_checker.html.
>
> Rename page2.html to password_tips.html.
>
> Update the Flask template references.

AI generated the initial Flask structure and routes for `/`, `/check`, and `/guide`. It also helped rename the checker and tips templates and update the routes that load them.
