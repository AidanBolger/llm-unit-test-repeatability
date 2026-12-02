import math

import pytest
import subject_colorsys


TOL = 1e-12


def assert_rgb_close(actual, expected):
    assert len(actual) == 3
    for actual_component, expected_component in zip(actual, expected):
        assert actual_component == pytest.approx(expected_component, abs=TOL)


def test_all_public_functions_are_exported():
    assert subject_colorsys.__all__ == [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ]


@pytest.mark.parametrize(
    "rgb, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.5187, 0.2127)),
        ((0.0, 1.0, 0.0), (0.59, -0.2743, -0.2111)),
        ((0.0, 0.0, 1.0), (0.11, -0.2453, 0.1673)),
        ((0.5, 0.5, 0.5), (0.5, 0.0, 0.0)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert subject_colorsys.rgb_to_yiq(*rgb) == pytest.approx(expected)


def test_rgb_to_yiq_returns_tuple():
    result = subject_colorsys.rgb_to_yiq(0.2, 0.4, 0.6)
    assert isinstance(result, tuple)
    assert len(result) == 3


@pytest.mark.parametrize(
    "yiq, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((0.0, -1.0, 0.0), (0.0, 0.27478764629897834, 1.0)),
    ],
)
def test_yiq_to_rgb(yiq, expected):
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


@pytest.mark.parametrize(
    "yiq, expected",
    [
        ((-1.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((2.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, -10.0, 10.0), (1.0, 0.0, 1.0)),
        ((0.5, 10.0, -10.0), (0.0, 1.0, 0.0)),
    ],
)
def test_yiq_to_rgb_clamps_components(yiq, expected):
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


@pytest.mark.parametrize(
    "rgb, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.5, 0.0)),
        ((1.0, 0.0, 0.0), (0.0, 0.5, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 0.5, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 0.5, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 0.5, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 0.5, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 0.5, 1.0)),
    ],
)
def test_rgb_to_hls(rgb, expected):
    assert subject_colorsys.rgb_to_hls(*rgb) == pytest.approx(expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.9, 0.2, 0.4),
        (0.1, 0.8, 0.3),
    ],
)
def test_rgb_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    assert_rgb_close(subject_colorsys.hls_to_rgb(*hls), rgb)


@pytest.mark.parametrize(
    "hls, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.7, 0.4, 0.0), (0.4, 0.4, 0.4)),
        ((0.0, 0.5, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 3.0, 0.5, 1.0), (0.0, 1.0, 0.0)),
        ((2.0 / 3.0, 0.5, 1.0), (0.0, 0.0, 1.0)),
    ],
)
def test_hls_to_rgb(hls, expected):
    assert_rgb_close(subject_colorsys.hls_to_rgb(*hls), expected)


def test_hls_to_rgb_achromatic_ignores_hue():
    for hue in (-2.0, 0.0, 0.25, 1.0, 3.0):
        assert_rgb_close(
            subject_colorsys.hls_to_rgb(hue, 0.37, 0.0),
            (0.37, 0.37, 0.37),
        )


@pytest.mark.parametrize(
    "rgb, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.0, 0.5)),
        ((1.0, 0.0, 0.0), (0.0, 1.0, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 1.0, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 1.0, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 1.0, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 1.0, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 1.0, 1.0)),
    ],
)
def test_rgb_to_hsv(rgb, expected):
    assert subject_colorsys.rgb_to_hsv(*rgb) == pytest.approx(expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.9, 0.2, 0.4),
        (0.1, 0.8, 0.3),
    ],
)
def test_rgb_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    assert_rgb_close(subject_colorsys.hsv_to_rgb(*hsv), rgb)


@pytest.mark.parametrize(
    "hsv, expected",
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 0.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.75, 0.0, 0.4), (0.4, 0.4, 0.4)),
        ((0.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 6.0, 1.0, 1.0), (1.0, 1.0, 0.0)),
        ((1.0 / 3.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 1.0, 1.0), (0.0, 1.0, 1.0)),
        ((2.0 / 3.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((5.0 / 6.0, 1.0, 1.0), (1.0, 0.0, 1.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
    ],
)
def test_hsv_to_rgb(hsv, expected):
    assert_rgb_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


def test_hsv_to_rgb_wraps_hue():
    expected = subject_colorsys.hsv_to_rgb(0.25, 0.8, 0.9)
    for hue in (1.25, -0.75, 2.25):
        assert_rgb_close(
            subject_colorsys.hsv_to_rgb(hue, 0.8, 0.9),
            expected,
        )


def test_hsv_to_rgb_achromatic_ignores_hue():
    for hue in (-2.0, 0.0, 0.5, 1.0, 3.0):
        assert_rgb_close(
            subject_colorsys.hsv_to_rgb(hue, 0.0, 0.42),
            (0.42, 0.42, 0.42),
        )


def test_yiq_round_trip_for_neutral_colors():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        yiq = subject_colorsys.rgb_to_yiq(value, value, value)
        assert yiq == pytest.approx((value, 0.0, 0.0))
        assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), (value, value, value))


def test_yiq_round_trip_for_primary_colors():
    for rgb in (
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
    ):
        yiq = subject_colorsys.rgb_to_yiq(*rgb)
        assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), rgb)


def test_yiq_to_rgb_clamps_each_channel_independently():
    result = subject_colorsys.yiq_to_rgb(0.5, 10.0, 10.0)
    assert len(result) == 3
    assert all(0.0 <= component <= 1.0 for component in result)


@pytest.mark.parametrize(
    "function, args",
    [
        (subject_colorsys.rgb_to_yiq, (0.1, 0.2)),
        (subject_colorsys.yiq_to_rgb, (0.1, 0.2)),
        (subject_colorsys.rgb_to_hls, (0.1, 0.2)),
        (subject_colorsys.hls_to_rgb, (0.1, 0.2)),
        (subject_colorsys.rgb_to_hsv, (0.1, 0.2)),
        (subject_colorsys.hsv_to_rgb, (0.1, 0.2)),
    ],
)
def test_conversion_functions_require_three_arguments(function, args):
    with pytest.raises(TypeError):
        function(*args)


@pytest.mark.parametrize(
    "function, args",
    [
        (subject_colorsys.rgb_to_yiq, (0.1, 0.2, 0.3, 0.4)),
        (subject_colorsys.yiq_to_rgb, (0.1, 0.2, 0.3, 0.4)),
        (subject_colorsys.rgb_to_hls, (0.1, 0.2, 0.3, 0.4)),
        (subject_colorsys.hls_to_rgb, (0.1, 0.2, 0.3, 0.4)),
        (subject_colorsys.rgb_to_hsv, (0.1, 0.2, 0.3, 0.4)),
        (subject_colorsys.hsv_to_rgb, (0.1, 0.2, 0.3, 0.4)),
    ],
)
def test_conversion_functions_reject_extra_arguments(function, args):
    with pytest.raises(TypeError):
        function(*args)


@pytest.mark.parametrize(
    "function, args",
    [
        (subject_colorsys.rgb_to_yiq, ("red", 0.0, 0.0)),
        (subject_colorsys.rgb_to_hls, ("red", 0.0, 0.0)),
        (subject_colorsys.rgb_to_hsv, ("red", 0.0, 0.0)),
    ],
)
def test_rgb_conversions_reject_non_numeric_components(function, args):
    with pytest.raises(TypeError):
        function(*args)


def test_rgb_to_hls_equal_components():
    for value in (0.0, 0.2, 0.5, 0.8, 1.0):
        assert subject_colorsys.rgb_to_hls(value, value, value) == (
            0.0,
            value,
            0.0,
        )


def test_rgb_to_hsv_equal_components():
    for value in (0.0, 0.2, 0.5, 0.8, 1.0):
        assert subject_colorsys.rgb_to_hsv(value, value, value) == (
            0.0,
            0.0,
            value,
        )


def test_hls_saturation_boundary_at_lightness_half():
    below = subject_colorsys.rgb_to_hls(0.8, 0.2, 0.2)
    at = subject_colorsys.rgb_to_hls(1.0, 0.0, 0.0)
    above = subject_colorsys.rgb_to_hls(0.8, 0.4, 0.4)

    assert below[2] == pytest.approx(0.6 / 1.0)
    assert at[2] == pytest.approx(1.0)
    assert above[2] == pytest.approx(0.5)


def test_hsv_to_rgb_sector_boundaries():
    expected = [
        (1.0, 0.0, 0.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
        (1.0, 0.0, 1.0),
    ]

    for index, rgb in enumerate(expected):
        assert_rgb_close(
            subject_colorsys.hsv_to_rgb(index / 6.0, 1.0, 1.0),
            rgb,
        )


def test_conversion_results_are_tuples():
    functions_and_args = [
        (subject_colorsys.rgb_to_yiq, (0.2, 0.3, 0.4)),
        (subject_colorsys.yiq_to_rgb, (0.3, 0.1, 0.1)),
        (subject_colorsys.rgb_to_hls, (0.2, 0.3, 0.4)),
        (subject_colorsys.hls_to_rgb, (0.2, 0.3, 0.4)),
        (subject_colorsys.rgb_to_hsv, (0.2, 0.3, 0.4)),
        (subject_colorsys.hsv_to_rgb, (0.2, 0.3, 0.4)),
    ]

    for function, args in functions_and_args:
        result = function(*args)
        assert isinstance(result, tuple)
        assert len(result) == 3


def test_hls_and_hsv_conversions_are_deterministic():
    rgb = (0.23, 0.67, 0.41)

    hls_first = subject_colorsys.rgb_to_hls(*rgb)
    hls_second = subject_colorsys.rgb_to_hls(*rgb)
    hsv_first = subject_colorsys.rgb_to_hsv(*rgb)
    hsv_second = subject_colorsys.rgb_to_hsv(*rgb)

    assert hls_first == hls_second
    assert hsv_first == hsv_second


def test_yiq_conversion_is_deterministic():
    rgb = (0.23, 0.67, 0.41)

    first = subject_colorsys.rgb_to_yiq(*rgb)
    second = subject_colorsys.rgb_to_yiq(*rgb)

    assert first == second
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*first), rgb)


def test_hls_to_rgb_wraps_hue():
    expected = subject_colorsys.hls_to_rgb(0.25, 0.5, 0.8)

    for hue in (1.25, -0.75, 2.25):
        assert_rgb_close(
            subject_colorsys.hls_to_rgb(hue, 0.5, 0.8),
            expected,
        )


def test_hls_to_rgb_boundary_hues():
    expected = subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0)

    assert_rgb_close(
        subject_colorsys.hls_to_rgb(1.0, 0.5, 1.0),
        expected,
    )
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(-1.0, 0.5, 1.0),
        expected,
    )


def test_hsv_to_rgb_preserves_value_at_zero_saturation():
    for value in (0.0, 0.1, 0.5, 0.9, 1.0):
        assert subject_colorsys.hsv_to_rgb(0.37, 0.0, value) == (
            value,
            value,
            value,
        )


def test_hls_to_rgb_preserves_lightness_at_zero_saturation():
    for lightness in (0.0, 0.1, 0.5, 0.9, 1.0):
        assert subject_colorsys.hls_to_rgb(0.37, lightness, 0.0) == (
            lightness,
            lightness,
            lightness,
        )


def test_rgb_to_yiq_linear_combination():
    rgb = (0.2, 0.4, 0.6)
    expected_y = 0.30 * 0.2 + 0.59 * 0.4 + 0.11 * 0.6
    expected_i = 0.74 * (0.2 - expected_y) - 0.27 * (0.6 - expected_y)
    expected_q = 0.48 * (0.2 - expected_y) + 0.41 * (0.6 - expected_y)

    assert subject_colorsys.rgb_to_yiq(*rgb) == pytest.approx(
        (expected_y, expected_i, expected_q)
    )