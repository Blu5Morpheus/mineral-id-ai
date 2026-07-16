import numpy as np

from mineral_id_ai import DEFAULT_CLASSES, predict_from_logits, softmax


def test_softmax_is_a_distribution():
    p = softmax(np.array([1.0, 2.0, 3.0]))
    assert np.isclose(p.sum(), 1.0)
    assert np.all(p >= 0.0)


def test_softmax_is_shift_invariant():
    a = softmax(np.array([1.0, 2.0, 3.0]))
    b = softmax(np.array([1.0, 2.0, 3.0]) + 100.0)
    assert np.allclose(a, b)


def test_predict_returns_top_class():
    logits = np.zeros(len(DEFAULT_CLASSES))
    logits[3] = 10.0
    name, conf = predict_from_logits(logits, DEFAULT_CLASSES)
    assert name == DEFAULT_CLASSES[3]
    assert conf > 0.9
