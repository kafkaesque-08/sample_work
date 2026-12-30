# Checking AI skill tags on job descriptions

A job board uses a model to tag the skills each job description asks for, and matches students to roles on those tags. This project measures how often the tags are right, how often skills are missed, and how the model fails.

All data is made up for the task.

## Results (all 50 descriptions)

| Measure | Count | Rate |
|---|---|---|
| Tags right (synonyms accepted) | 172 / 200 | 86.0% |
| Tags right (exact list name only) | 154 / 200 | 77.0% |
| Required skills missed | 25 / 177 | 14.1% |
| Nice-to-have skills missed | 30 / 50 | 60.0% |

Three failures: stated skills are dropped, unsupported tags are added, and right skills are written under the wrong name.

## What is here

| File | What it is |
|---|---|
| `skill-tag-writeup.docx` | One-page write-up: the check, numbers, failures and suggested fix |
| `skill-tag-labels.xlsx` | Labels. Tabs: **Summary**, **By description** (right, wrong, missing) and **By tag** |
| `check.py` | Script that labels each tag |
| `skill-list.csv` | The allowed skills |
| `job-descriptions-tagged.csv` | 50 job descriptions with the model's tags |

## How to test it

You need Python 3. No packages to install.

**1. Run the check**

```bash
python check.py skill-list.csv job-descriptions-tagged.csv > labels.csv
```

`labels.csv` has one row per tag or missed skill, with a verdict of `right`, `wrong` or `missed`.

**2. Count the verdicts**

```bash
python -c "import csv,collections; print(collections.Counter((r['verdict'], r['requirement']) for r in csv.DictReader(open('labels.csv'))))"
```

You should see:

| Verdict, requirement | Count |
|---|---|
| right, required | 152 |
| right, nice | 20 |
| wrong, (blank) | 28 |
| missed, required | 25 |
| missed, nice | 30 |

**3. Spot-check by hand**

Open `job-descriptions-tagged.csv`, read a few descriptions and compare with `labels.csv`. Good ones to try: `JD010`, `JD023`, `JD046`.

## Rules used

- **Right:** the skill is on the list and named in the description.
- **Wrong:** the skill is not on the list, or is not named in the description.
- **Missed:** a named skill has no tag.
- **Synonyms:** `Node`, `Postgres`, `JS`, `Excel`, `Financial Modeling`, `ML`, `Social Media` and `API` count as the matching list skill.

## Limits

- `check.py` only reads the sentence patterns found in these 50 descriptions. It stops with an error on wording it cannot parse, so it is not a general skill extractor.
- The suggested fix has not been built or tested.

## AI use

An AI tool (Claude) wrote the check rules, code, labels and first drafts of the write-up and this README.
