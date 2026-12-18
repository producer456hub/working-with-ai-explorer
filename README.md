# Working with AI: explore the occupation data

An interactive page for exploring the published results of the Microsoft Research study
"Working with AI: Measuring the Applicability of Generative AI to Occupations".

Live page: https://producer456hub.github.io/working-with-ai-explorer/

## Where the data came from

All figures come from the authors' own results files, version 1.1:

- Paper: Kiran Tomlinson, Sonia Jaffe, Will Wang, Scott Counts and Siddharth Suri.
  *Working with AI: Measuring the Applicability of Generative AI to Occupations.* NeurIPS 2026.
  https://arxiv.org/abs/2507.07935
- Data: https://github.com/microsoft/working-with-ai (CC BY 4.0)
- Study page: https://www.microsoft.com/en-us/research/publication/working-with-ai-measuring-the-occupational-implications-of-generative-ai/

The study analysed 200,000 anonymized conversations with Microsoft Bing Copilot in the United States
between 1 January and 30 September 2024. The files in `data/` are unmodified copies of
`ai_applicability_scores.csv`, `soc_metrics.csv` and `iwa_metrics.csv`, with the authors' licence and notice.
The page rounds values to four decimal places and groups occupations by the first two digits of their
occupation code. Job-family averages on the page are plain averages, not weighted by employment.

The data builds on O*NET 29.0 by the U.S. Department of Labor, Employment and Training Administration
(CC BY 4.0), and on occupation codes from the U.S. Bureau of Labor Statistics (public domain).

## What the score does not mean

In the authors' words, the metrics "should not be misconstrued or misrepresented as measuring the ability
of AI to replace jobs".

## Not affiliated

This is an independent project. It is not made, reviewed or endorsed by Microsoft or the study's authors.

## Rebuilding

`python build/build.py data build/template.html index.html` packs the CSV files in `data/` into the page.
