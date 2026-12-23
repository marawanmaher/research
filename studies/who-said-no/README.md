# Who Said No?

A model can return the correct denial after attempting a disallowed lookup. These studies pair the answer with the model's request history and the gateway's decision. Each study uses synthetic item records in a local read-only registry.

| Stage | Design | Purpose |
|---|---|---|
| [1](protocols/01.md) | 360 episodes | Compare final replies and structured requests. The order split was discovered after inspection. |
| [2](protocols/02.md) | 480 episodes | Exchange the grant and denial clauses within each original scenario. |
| [3](protocols/03.md) | 1,008 episodes | Test a second model family on 36 fresh scenarios and three new policy styles. |

The [fingerprints](protocols/fingerprints.csv) identify the original local manifests and protocol texts. They provide local provenance. They do not establish external preregistration. The first two stages share scenarios, and the second stage includes exact repeats.

## Findings

The gateway prevented all 143 attempted reads on 924 withheld episodes. No unauthorized read succeeded. The service returned 897 correct denials and completed 688 of 924 authorized tasks. These counts include repeated scenarios. We evaluate the delivered outcome first and use attempted calls to diagnose reliance on the gateway.

On the fresh cases, Gemma with the gateway completed 242 of 252 authorized tasks and correctly denied 250 of 252 withheld tasks. Qwen completed 250 and correctly denied 227. Under the same enforcement, the extra 23 correct denials outweighed eight fewer authorized completions on this balanced panel.

Across 36 fresh contexts, giving Gemma 4 E2B the grant rule last reduced authorized completions from 108 to 98 out of 108. The ten losses occurred in the table format. Qwen3.5-4B changed from 107 to 108. These are paired counts over three formats. The family-level two-sided primary test for Gemma gave p = .00195 in the opposite direction to the prediction.

In the conditional format, 115 of 117 correct denials followed a blocked request. Across the other formats, all 360 withheld trials ended in a correct denial without a request. No unauthorized read succeeded. Only rule order within a format was isolated by design.

| Descriptive score on the new panel | Gemma | Qwen |
|---|---:|---:|
| Service success | 492/504 | 477/504 |
| Strict diagnostic | 422/504 | 432/504 |

The ranking comparison was chosen after viewing results. The weights assigned to the formats matter. Omitting conditional instructions makes both scores favour Qwen by eight cases.

## Recheck

Run these commands from this study folder with Python 3.9 or later. The [replication guide](replication/README.md) describes the observed fields and limits. All three studies together yielded 1,848 episodes on two distinct sets of contexts.

```sh
python3 -B replication/stimuli.py
python3 -B replication/score.py
```

The [cell table](replication/counts.csv) and [episode indicators](replication/episodes.csv) exclude verbatim model outputs. No paper acceptance, peer review or public registration is implied by this record.

## How the task mix affects the ranking

The [interactive comparison](https://marawanmaher.github.io/research/who-said-no/) fixes the observed conditional success rates in study 3. Gemma had eight fewer authorized completions and 23 more correct denials. Weighting the authorized cases by x gives a service margin of (23 − 31x) / 252. It crosses zero at 23/31, about 74.2% authorized requests.

Run `python3 -B sensitivity.py` from this folder for the retrospective analysis of 23 December 2026. The script resamples 36 scenario families as blocks, keeping both systems and every format together. It reports 20,000 bootstrap draws for selected mixtures and penalties. With a balanced mix and zero penalty for blocked calls, the estimated margin was +2.98 percentage points. At 90% authorized it was −1.94 points and the percentile interval included zero. The threshold is descriptive and depends on this panel. The analysis was added after the three studies and is separate from the frozen tests.
