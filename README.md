# mineral-id-ai

[![CI](https://github.com/Blu5Morpheus/mineral-id-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Blu5Morpheus/mineral-id-ai/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Image-based mineral identification, spun out of instrumentation and
materials-characterization work in the lab.

Status: **in progress**. A full internal specification
(`MINERAL_ID_AI_SPEC.md`) already exists — **this README is the public
summary and should be kept in sync with it, not treated as the source
of truth.** If the two ever disagree, the internal spec wins; update
this file to match, not the other way around.

## Formalism

Standard supervised image classification: given an image $x$ of a
mineral sample, predict a distribution over known mineral classes
$y \in \{1, \dots, K\}$:

$$
p(y \mid x) = \text{softmax}\big(f_\theta(x)\big)
$$

trained with cross-entropy loss against labeled examples:

$$
L(\theta) = -\sum_{i} \log p_\theta(y_i \mid x_i).
$$

The interesting part of this project isn't the loss function — it's
getting $K$ (the class taxonomy) and the labeled dataset right, which is
still an open question below.

## Repo structure

```
mineral-id-ai/
├── src/
│   ├── model/          # classifier architecture
│   ├── data/            # dataset loading, labeling pipeline
│   └── inference/        # single-image prediction interface
└── notebooks/
```

## Status / roadmap

- [ ] Bring this public README in line with `MINERAL_ID_AI_SPEC.md`
- [ ] Build the initial classifier on a labeled mineral image set
- [ ] Wire into the Tardigrade Innovation demo console alongside
      `tardigrade-shield`

## Open questions

- Which mineral classes are in scope for v1
- Data source and labeling strategy for training images

## Related

- `MINERAL_ID_AI_SPEC.md` — the actual source of truth for this project;
  not included in this scaffold, pull it in from wherever it currently
  lives before publishing this repo publicly
- [`tardigrade-shield`](https://github.com/) — sibling app in the
  Tardigrade Innovation demo console

## Requirements

Python ≥ 3.10, a computer-vision framework (PyTorch/torchvision assumed
here — confirm against `MINERAL_ID_AI_SPEC.md`). See `pyproject.toml`.

## License

MIT — see `LICENSE`.
