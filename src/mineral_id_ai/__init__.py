"""mineral_id_ai -- image-based mineral identification.

Standard supervised image classification: ``p(y | x) = softmax(f_theta(x))``.
The interesting part is the class taxonomy and labeled dataset (open questions
in README), not the loss. The post-processing (softmax, top-k prediction) is
runnable; the torch classifier and dataset pipeline are documented surfaces.

Note: the internal ``MINERAL_ID_AI_SPEC.md`` is the source of truth for this
project; this package's public interface should be kept in sync with it.
"""

from __future__ import annotations

__version__ = "0.1.0"

from .inference import predict_from_logits, softmax
from .taxonomy import DEFAULT_CLASSES

__all__ = ["softmax", "predict_from_logits", "DEFAULT_CLASSES", "__version__"]
