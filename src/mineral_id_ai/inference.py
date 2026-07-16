"""Single-image prediction interface.

Post-processing (softmax over logits, top-class selection) is implemented and
tested here. Loading a trained classifier and running it on an image is a
documented surface pending the model (:mod:`mineral_id_ai.model`) and dataset.
"""

from __future__ import annotations

from typing import Sequence

import numpy as np


def softmax(logits: np.ndarray) -> np.ndarray:
    """Numerically stable softmax over the last axis."""
    logits = np.asarray(logits, dtype=float)
    shifted = logits - logits.max(axis=-1, keepdims=True)
    exp = np.exp(shifted)
    return exp / exp.sum(axis=-1, keepdims=True)


def predict_from_logits(
    logits: np.ndarray, classes: Sequence[str]
) -> tuple[str, float]:
    """Return the ``(class_name, confidence)`` for the top logit.

    Args:
        logits: 1-D array of class logits.
        classes: class names aligned with the logit axis.

    Returns:
        The most probable class name and its softmax probability.
    """
    probs = softmax(np.asarray(logits, dtype=float))
    top = int(np.argmax(probs))
    return classes[top], float(probs[top])
