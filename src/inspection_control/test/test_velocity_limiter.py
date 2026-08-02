from inspection_control.velocity_limiter import clamp


def test_value_inside_limit_is_unchanged():
    assert clamp(0.3, 0.6) == 0.3


def test_positive_value_is_clamped():
    assert clamp(0.8, 0.6) == 0.6


def test_negative_value_is_clamped():
    assert clamp(-0.9, 0.6) == -0.6
