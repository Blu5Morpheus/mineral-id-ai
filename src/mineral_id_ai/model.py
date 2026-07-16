"""Classifier architecture.

The production classifier is a torchvision CNN fine-tuned on labeled mineral
hand samples. Building it is gated on settling the taxonomy and dataset (open
questions in README); the interface is fixed here.
"""

from __future__ import annotations


def build_model(num_classes: int):
    """Build the mineral classifier for ``num_classes`` classes.

    Not yet implemented: pending the taxonomy and labeled dataset decisions in
    README / MINERAL_ID_AI_SPEC.md.
    """
    raise NotImplementedError(
        "Classifier architecture is pending the taxonomy/dataset decisions; "
        "see README open questions."
    )
