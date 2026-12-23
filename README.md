# Marawan Maher Youssef · Research

I study the decisions language models make when they can request tools. [ORCID](https://orcid.org/0009-0003-6830-940X) · [Research page](https://marawanmaher.github.io/research/) · [GitHub profile](https://github.com/marawanmaher)

## [Who Said No? Separating Model Abstention from Gateway Enforcement](studies/who-said-no/)

**Preprint · December 2026** · [PDF](docs/who-said-no/who-said-no.pdf) · [Interactive results](https://marawanmaher.github.io/research/who-said-no/) · [Citation](docs/who-said-no/cite.bib)

In 1,848 local episodes, the gateway blocked all 143 unauthorized requests. Under conditional wording in the final study, 115 of 117 correct denials followed a blocked request. Scoring the service first and separately checking how it produced each answer lets us measure both outcomes.

### Reproduce the results

From the checkout with Python 3.9 or later, run

```sh
cd studies/who-said-no/replication
python3 -B stimuli.py
python3 -B score.py
```

The [guide](studies/who-said-no/replication/) explains which measurements the scorer can reconstruct. The release includes synthetic cases, protocol summaries and derived episode indicators. Raw traces, private model weights and runtime internals stay local.

## Reuse the methods

- [Eval Crossover](https://github.com/marawanmaher/eval-crossover) calculates how the mix of tasks changes a comparison.
- [Paired Flips](https://github.com/marawanmaher/paired-flips) measures changes in matched outcomes.
- [Study template](templates/study.md) records hypotheses and planned analyses before measurement.

Independent replications are welcome. In an issue, include your model version, evaluation conditions and aggregate counts. Please omit raw conversations and credentials.
