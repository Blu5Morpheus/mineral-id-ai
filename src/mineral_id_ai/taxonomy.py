"""Mineral class taxonomy.

Which mineral classes are in scope for v1 is an open question (see README);
this default list is a placeholder taxonomy of common hand-sample minerals,
to be reconciled against ``MINERAL_ID_AI_SPEC.md`` before training.
"""

from __future__ import annotations

DEFAULT_CLASSES: tuple[str, ...] = (
    "quartz",
    "feldspar",
    "mica",
    "calcite",
    "pyrite",
    "galena",
    "hematite",
    "magnetite",
    "gypsum",
    "fluorite",
)
