# The periodic table of the future: study data

[Español](LEEME.md) · [Read the study](https://thisissymbiosis.co/study) · [Data dictionary](DICTIONARY.md) · [Known limits](LIMITS.md)

How many of 90 technologies will be in wide use between now and 2100? In 2050, between 20 and 57. The data can say how many. It can't say which ones.

This repository holds the data behind that answer, so that you can check it, reuse it or show us where it is wrong. **No outside expert has reviewed this study yet.** That is why it is here.

## Start here

- **To look around:** open [the Excel file](excel/periodic-table-of-the-future.xlsx). It has every table.
- **To work with it:** use the CSV files in [`data/en`](data/en). The same tables are in Spanish in [`data/es`](data/es).
- **To check our figures:** run `python3 check.py`. It recomputes the results from the tables and needs nothing installed.

## What is in it

| Table | Rows | Contents |
| --- | --- | --- |
| [`technologies`](data/en/technologies.csv) | 90 | Chances, ranges and dates |
| [`articles`](data/en/articles.csv) | 280 | The scientific articles, how much of each was read, what we took from it and its main limit |
| [`past_cases`](data/en/past_cases.csv) | 149 | Technologies of the past, failures included, with the prediction for each and what really happened |
| [`hypotheses`](data/en/hypotheses.csv) | 6 | Pass marks set before the test, and results |
| [`count_by_year`](data/en/count_by_year.csv) | 74 | How many will be in use, year by year |
| [`jobs`](data/en/jobs.csv), [`job_tasks`](data/en/job_tasks.csv) | 39 jobs | What share of their tasks a machine could do |

There are ten more, all explained in the [dictionary](DICTIONARY.md).

## What the test showed

Four hypotheses passed and two failed.

| Hypothesis | Result | |
| --- | --- | --- |
| The intervals are honest | 147 of 149 | Passed |
| The model beats a simple rule | The difference may be chance | **Failed** |
| It tells what arrives from what does not | 0.57, where 0.50 is a coin toss | **Failed** |
| Lead times differ by field | A small improvement that may be chance | Passed |
| It reproduces the present from the past | 5 of 5 | Passed |
| The jobs model measures something real | 0.58 against the ILO index | Passed |

## Tell us where it is wrong

[Open an issue](../../issues/new/choose). The most useful ones name a row and give a source: a wrong date, an article we misread, a past case that should not be there. We will answer in public, correct what needs correcting and record it in the [change log](CHANGELOG.md). Please read [how contributions work](CONTRIBUTING.md) first.

You can also write to carmonpa@pm.me.

## What is not in it

- **The articles themselves.** They belong to their authors and publishers. You get the reference, the link and our notes.
- **The research protocol and the program that makes the predictions.** We describe the steps [on the website](https://thisissymbiosis.co/method), but we don't publish the full protocol. This means you can check the results, but you can't rerun the whole study from here.
- **The 40 cases used to tune the model.** Only the 149 test cases are published.

## Use it

**Free for non-commercial use.** You can copy, change and share the data under [Creative Commons Attribution-NonCommercial 4.0](LICENSE), if you credit it and say what you changed. Research, teaching, journalism and personal projects that don't aim to make money are welcome.

**Commercial use needs a licence from us.** That includes selling the data, building it into a paid product or service, or using it in paid client work. [What that means and how to ask](COMMERCIAL.md).

© 2026 Symbiosis. All other rights reserved, including database rights.

> Symbiosis (2026). *The periodic table of the future: study data*. Version 1.0.0. thisissymbiosis.co/study

If you quote a figure, quote its range too.

The job tasks are adapted from [O\*NET](https://www.onetcenter.org/database.html), by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA), used under CC BY 4.0. O\*NET® is a trademark of USDOL/ETA. They also use the [ESCO](https://esco.ec.europa.eu/) classification of the European Commission. We have shortened, merged and translated them. Our terms don't limit what you can do with the original O\*NET database and ESCO classification. USDOL/ETA and the European Commission have not approved, endorsed or tested these changes.

Made with an AI from Anthropic and directed by a person. This is research, not medical, legal or investment advice.
