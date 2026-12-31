# Data dictionary

Every table and every column. An empty cell means there is no value, not zero.

## technologies

The 90 technologies, with chances, ranges and dates.

| Column | Meaning |
| --- | --- |
| `symbol` | Short id used across all tables |
| `name` | Technology |
| `field` | One of ten fields |
| `status` | deployed: already in wide use, checked, not predicted. projected: dates come from the historical model. speculative: never demonstrated, so there is no historical basis and the figures are judgement |
| `origin_year` | Year the principle was first shown to work. Empty if never shown |
| `p_2035` | Chance (%) of being in wide use by 2035 |
| `p_2050` | Same, by 2050 |
| `p_2075` | Same, by 2075 |
| `p_2100` | Same, by 2100 |
| `year_low_80` | If it arrives: start of the 80% range |
| `year_high_80` | End of the 80% range |
| `year_low_95` | Start of the 95% range. Projected only |
| `year_high_95` | End of the 95% range. Projected only |
| `technical_readiness` | 1 to 9. A judgement based on the articles |
| `market_usd_bn` | Market size, billions of US dollars |
| `market_year` | Year of that figure |
| `market_scope` | What the figure covers |
| `market_confidence` | high, medium or low |
| `depends_on` | Symbols it relies on |
| `description` | What it is |
| `today` | Where it stands |
| `barrier` | What holds it back |
| `early_signal` | What would show it is coming sooner |

## articles

The scientific articles behind each technology.

| Column | Meaning |
| --- | --- |
| `technology` | Symbol |
| `role` | What the article is used for |
| `title` | Title |
| `authors` | Authors |
| `year` | Year |
| `journal` | Journal or repository |
| `doi` | DOI |
| `arxiv` | arXiv id |
| `url` | Link, if there is no DOI |
| `read` | How much was read: full, part, abstract only, record only |
| `peer_reviewed` | 1 yes, 0 no |
| `finding` | What we took from it, in our words |
| `limitation` | Its main limit |
| `published_correction` | Correction issued by the journal, if any |

## other_sources

News, reports and official pages.

| Column | Meaning |
| --- | --- |
| `used_in` | technology, factor or field |
| `id` | Symbol or name |
| `title` | Title |
| `url` | Link |
| `date` | Date |
| `headline_only` | 1: only the headline was seen |

## past_cases

149 technologies of the past used to test the model.

| Column | Meaning |
| --- | --- |
| `id` | Case number |
| `name` | Technology of the past |
| `field` | Field |
| `origin_year` | First documented demonstration |
| `arrival_year` | Routine commercial use, at 20% or more of the peak in its main market. Empty if it has not arrived |
| `outcome` | arrived, failed (no sale or development in 20 years) or pending |
| `low_95` | The model’s interval for the arrival year, if it arrives, made with what was known in the origin year |
| `low_80` | Same, 80% |
| `high_80` | Same, 80% |
| `high_95` | Same, 95% |
| `p_arrived_2026` | Chance, given by the model, of having arrived by 2026 (0 to 1) |
| `inside_95` | 1 if the full 95% prediction holds. It includes “after 2026 or never” |
| `inside_95_if_arrived` | 1 if the real year falls inside, only for cases that arrived |
| `dating` | How the dates were settled |

## past_case_sources

Where each past date comes from.

| Column | Meaning |
| --- | --- |
| `case_id` | Case number |
| `title` | Title |
| `url` | Link |

## hypotheses

The six hypotheses, with pass marks and results.

| Column | Meaning |
| --- | --- |
| `id` | Hypothesis |
| `claim` | What was claimed |
| `pass_rule` | Pass mark, set before the test |
| `result` | Result |
| `passed` | 1 yes, 0 no |

## count_by_year

How many of the 90 will be in use, 2027 to 2100.

| Column | Meaning |
| --- | --- |
| `year` | Year |
| `low_95` | How many of the 90 are in use: lower end, 95% |
| `low_80` | Lower end, 80% |
| `central` | Central value |
| `high_80` | Upper end, 80% |
| `high_95` | Upper end, 95% |

## present_from_the_past

The model placed in five past years.

| Column | Meaning |
| --- | --- |
| `from_year` | The model only knows what was known then |
| `demonstrated` | Technologies already demonstrated |
| `in_use_2026` | Really in use in 2026 |
| `low_95` | Prediction, lower end |
| `central` | Prediction, central |
| `high_95` | Prediction, upper end |

## scenario_general_ai_2032

What if general AI arrived in 2032.

| Column | Meaning |
| --- | --- |
| `symbol` | Symbol |
| `year` | Year |
| `p` | Chance (%) of wide use if general AI arrived in 2032. An assumption, not a forecast |

## fields

The ten fields.

| Column | Meaning |
| --- | --- |
| `field` | Field |
| `today` | Where it stands |
| `trend` | Where it is heading |
| `risk` | What could go wrong |

## factors

28 forces that speed up or slow down.

| Column | Meaning |
| --- | --- |
| `symbol` | Symbol |
| `name` | Factor |
| `effect` | speeds up or slows down |
| `strength` | 1 to 10, judgement |
| `effect_ia` | Artificial intelligence, 0 to 5, judgement |
| `effect_co` | Computing, 0 to 5, judgement |
| `effect_sa` | Medicine and longevity, 0 to 5, judgement |
| `effect_bi` | Biotech and neuro, 0 to 5, judgement |
| `effect_es` | Space, 0 to 5, judgement |
| `effect_ma` | Materials and making, 0 to 5, judgement |
| `effect_en` | Energy, 0 to 5, judgement |
| `effect_ro` | Robotics and mobility, 0 to 5, judgement |
| `effect_cl` | Climate, water and food, 0 to 5, judgement |
| `effect_di` | Digital society, 0 to 5, judgement |
| `when` | When it weighs most |
| `description` | What it is |
| `today` | Where it stands |
| `signal` | What to watch |

## combinations

29 hypotheses about several technologies at once.

| Column | Meaning |
| --- | --- |
| `id` | Id |
| `name` | Combination |
| `technologies` | Symbols that must all arrive |
| `p_before_2100` | Chance (%) before 2100 |
| `year_low` | If it happens: start of the range |
| `year_high` | End of the range |
| `last_to_arrive` | The one that sets the date |
| `hypothesis` | What would happen. No source behind it |
| `implication` | What it would imply |

## jobs

39 jobs, 2027 to 2100.

| Column | Meaning |
| --- | --- |
| `id` | Id |
| `name` | Job |
| `year` | Year |
| `automatable_share` | Average share (%) of its tasks a machine could do. It measures what is possible, not layoffs |
| `low_80` | Lower end, 80% |
| `high_80` | Upper end, 80% |

## jobs_vs_ilo

Our jobs figures next to the ILO index.

| Column | Meaning |
| --- | --- |
| `job` | Job |
| `automatable_share_2035` | Our average share (%) in 2035 |
| `ilo_exposure` | Exposure to generative AI, ILO Working Paper 140 (2025), 0 to 1 |

## job_tasks

The tasks of each job.

| Column | Meaning |
| --- | --- |
| `job_id` | Job id |
| `task` | Task, adapted from O*NET and ESCO |
| `weight` | Share (%) of the job |
| `machine_could_do` | How much of the task (%) a machine could do if its technologies arrive. Judgement |
| `technologies` | Symbols it needs |

## possible_new_jobs

49 jobs that could emerge.

| Column | Meaning |
| --- | --- |
| `id` | Id |
| `name` | Hypothetical job |
| `technologies` | Symbols it depends on |
| `p_2035` | Chance (%) that the technology is there in 2035. Not the chance that the job exists |
| `p_2050` | Same, 2050 |
| `p_2100` | Same, 2100 |
| `description` | What it would do |
| `why` | Why it could emerge |

## background_reading

Other studies and reports that were read.

| Column | Meaning |
| --- | --- |
| `topic` | Topic |
| `reference` | Reference |
| `url` | Link |
| `read` | How much was read |
| `finding` | What we took from it |
| `limitation` | Its main limit |
