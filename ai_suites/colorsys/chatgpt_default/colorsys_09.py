import pytest

import subject_colorsys


def assert_rgb_approx(actual, expected):
    assert actual == pytest.approx(expected, abs=1e-12)


def test_module_exports():
    expected = {
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    }
    assert set(subject_colorsys.__all__) == expected


# YIQ tests

def test_rgb_to_yiq_primary_colors():
    assert subject_colorsys.rgb_to_yiq(1.0, 0.0, 0.0) == pytest.approx(
        (0.30, 0.599, 0.213)
    )
    assert subject_colorsys.rgb_to_yiq(0.0, 1.0, 0.0) == pytest.approx(
        (0.59, -0.2773, -0.5251)
    )
    assert subject_colorsys.rgb_to_yiq(0.0, 0.0, 1.0) == pytest.approx(
        (0.11, -0.3217, 0.3129)
    )


def test_rgb_to_yiq_black_and_white():
    assert subject_colorsys.rgb_to_yiq(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)
    assert subject_colorsys.rgb_to_yiq(1.0, 1.0, 1.0) == (1.0, 0.0, 0.0)


def test_rgb_to_yiq_gray():
    assert subject_colorsys.rgb_to_yiq(0.5, 0.5, 0.5) == pytest.approx(
        (0.5, 0.0, 0.0)
    )


def test_rgb_to_yiq_mixed_color():
    r, g, b = 0.2, 0.4, 0.8
    y = 0.30 * r + 0.59 * g + 0.11 * b
    i = 0.74 * (r - y) - 0.27 * (b - y)
    q = 0.48 * (r - y) + 0.41 * (b - y)

    assert subject_colorsys.rgb_to_yiq(r, g, b) == pytest.approx(
        (y, i, q)
    )


def test_yiq_to_rgb_primary_and_neutral_colors():
    assert_rgb_approx(
        subject_colorsys.yiq_to_rgb(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.yiq_to_rgb(1.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
    )
    assert_rgb_approx(
        subject_colorsys.yiq_to_rgb(0.5, 0.0, 0.0),
        (0.5, 0.5, 0.5),
    )


def test_yiq_to_rgb_clamps_negative_components():
    result = subject_colorsys.yiq_to_rgb(-1.0, 0.0, 0.0)
    assert result == (0.0, 0.0, 0.0)


def test_yiq_to_rgb_clamps_components_above_one():
    result = subject_colorsys.yiq_to_rgb(2.0, 0.0, 0.0)
    assert result == (1.0, 1.0, 1.0)


def test_yiq_to_rgb_clamps_individual_components():
    result = subject_colorsys.yiq_to_rgb(0.5, 2.0, 0.0)

    assert result[0] == 1.0
    assert result[1] == pytest.approx(0.5 - 0.27478764629897834 * 2.0)
    assert result[2] == 0.0


def test_yiq_round_trip_for_rgb_colors():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (0.2, 0.3, 0.4),
        (0.8, 0.6, 0.2),
    ]

    for rgb in colors:
        yiq = subject_colorsys.rgb_to_yiq(*rgb)
        reconstructed = subject_colorsys.yiq_to_rgb(*yiq)
        assert_rgb_approx(reconstructed, rgb)


# HLS tests

def test_rgb_to_hls_black_and_white():
    assert subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0) == (
        0.0, 0.0, 0.0
    )
    assert subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0) == (
        0.0, 1.0, 0.0
    )


def test_rgb_to_hls_gray():
    assert subject_colorsys.rgb_to_hls(0.5, 0.5, 0.5) == (
        0.0, 0.5, 0.0
    )


def test_rgb_to_hls_primary_colors():
    assert subject_colorsys.rgb_to_hls(1.0, 0.0, 0.0) == pytest.approx(
        (0.0, 0.5, 1.0)
    )
    assert subject_colorsys.rgb_to_hls(0.0, 1.0, 0.0) == pytest.approx(
        (1.0 / 3.0, 0.5, 1.0)
    )
    assert subject_colorsys.rgb_to_hls(0.0, 0.0, 1.0) == pytest.approx(
        (2.0 / 3.0, 0.5, 1.0)
    )


def test_rgb_to_hls_secondary_colors():
    assert subject_colorsys.rgb_to_hls(1.0, 1.0, 0.0) == pytest.approx(
        (1.0 / 6.0, 0.5, 1.0)
    )
    assert subject_colorsys.rgb_to_hls(0.0, 1.0, 1.0) == pytest.approx(
        (0.5, 0.5, 1.0)
    )
    assert subject_colorsys.rgb_to_hls(1.0, 0.0, 1.0) == pytest.approx(
        (5.0 / 6.0, 0.5, 1.0)
    )


def test_rgb_to_hls_lightness_above_half():
    result = subject_colorsys.rgb_to_hls(0.8, 0.9, 1.0)

    assert result[0] == pytest.approx(0.5833333333333334)
    assert result[1] == pytest.approx(0.9)
    assert result[2] == pytest.approx(1.0 / 3.0)


def test_rgb_to_hls_lightness_below_half():
    result = subject_colorsys.rgb_to_hls(0.0, 0.2, 0.4)

    assert result == pytest.approx(
        (0.5833333333333334, 0.2, 1.0)
    )


def test_hls_to_rgb_achromatic_colors():
    assert subject_colorsys.hls_to_rgb(0.0, 0.0, 0.0) == (
        0.0, 0.0, 0.0
    )
    assert subject_colorsys.hls_to_rgb(0.5, 0.5, 0.0) == (
        0.5, 0.5, 0.5
    )
    assert subject_colorsys.hls_to_rgb(0.9, 1.0, 0.0) == (
        1.0, 1.0, 1.0
    )


def test_hls_to_rgb_primary_colors():
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0),
        (1.0, 0.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(1.0 / 3.0, 0.5, 1.0),
        (0.0, 1.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(2.0 / 3.0, 0.5, 1.0),
        (0.0, 0.0, 1.0),
    )


def test_hls_to_rgb_secondary_colors():
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(1.0 / 6.0, 0.5, 1.0),
        (1.0, 1.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(0.5, 0.5, 1.0),
        (0.0, 1.0, 1.0),
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(5.0 / 6.0, 0.5, 1.0),
        (1.0, 0.0, 1.0),
    )


def test_hls_to_rgb_lightness_boundaries():
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(0.0, 0.0, 1.0),
        (0.0, 0.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(0.0, 1.0, 1.0),
        (1.0, 1.0, 1.0),
    )


def test_hls_to_rgb_lightness_at_half():
    result = subject_colorsys.hls_to_rgb(0.0, 0.5, 0.5)

    assert_rgb_approx(result, (0.75, 0.25, 0.25))


def test_hls_to_rgb_lightness_above_half():
    result = subject_colorsys.hls_to_rgb(0.0, 0.75, 0.5)

    assert_rgb_approx(result, (0.875, 0.625, 0.625))


def test_hls_to_rgb_wraps_hue():
    expected = subject_colorsys.hls_to_rgb(0.25, 0.5, 1.0)

    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(1.25, 0.5, 1.0),
        expected,
    )
    assert_rgb_approx(
        subject_colorsys.hls_to_rgb(-0.75, 0.5, 1.0),
        expected,
    )


def test_hls_round_trip_for_rgb_colors():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.8, 0.7, 0.3),
    ]

    for rgb in colors:
        hls = subject_colorsys.rgb_to_hls(*rgb)
        reconstructed = subject_colorsys.hls_to_rgb(*hls)
        assert_rgb_approx(reconstructed, rgb)


# HSV tests

def test_rgb_to_hsv_black_and_white():
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (
        0.0, 0.0, 0.0
    )
    assert subject_colorsys.rgb_to_hsv(1.0, 1.0, 1.0) == (
        0.0, 0.0, 1.0
    )


def test_rgb_to_hsv_gray():
    assert subject_colorsys.rgb_to_hsv(0.5, 0.5, 0.5) == (
        0.0, 0.0, 0.5
    )


def test_rgb_to_hsv_primary_colors():
    assert subject_colorsys.rgb_to_hsv(1.0, 0.0, 0.0) == pytest.approx(
        (0.0, 1.0, 1.0)
    )
    assert subject_colorsys.rgb_to_hsv(0.0, 1.0, 0.0) == pytest.approx(
        (1.0 / 3.0, 1.0, 1.0)
    )
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 1.0) == pytest.approx(
        (2.0 / 3.0, 1.0, 1.0)
    )


def test_rgb_to_hsv_secondary_colors():
    assert subject_colorsys.rgb_to_hsv(1.0, 1.0, 0.0) == pytest.approx(
        (1.0 / 6.0, 1.0, 1.0)
    )
    assert subject_colorsys.rgb_to_hsv(0.0, 1.0, 1.0) == pytest.approx(
        (0.5, 1.0, 1.0)
    )
    assert subject_colorsys.rgb_to_hsv(1.0, 0.0, 1.0) == pytest.approx(
        (5.0 / 6.0, 1.0, 1.0)
    )


def test_rgb_to_hsv_mixed_color():
    result = subject_colorsys.rgb_to_hsv(0.2, 0.4, 0.8)

    assert result == pytest.approx(
        (0.6111111111111112, 0.75, 0.8)
    )


def test_hsv_to_rgb_achromatic_colors():
    assert subject_colorsys.hsv_to_rgb(0.0, 0.0, 0.0) == (
        0.0, 0.0, 0.0
    )
    assert subject_colorsys.hsv_to_rgb(0.5, 0.0, 0.5) == (
        0.5, 0.5, 0.5
    )
    assert subject_colorsys.hsv_to_rgb(1.0, 0.0, 1.0) == (
        1.0, 1.0, 1.0
    )


def test_hsv_to_rgb_primary_colors():
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(1.0 / 3.0, 1.0, 1.0),
        (0.0, 1.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(2.0 / 3.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
    )


def test_hsv_to_rgb_secondary_colors():
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(1.0 / 6.0, 1.0, 1.0),
        (1.0, 1.0, 0.0),
    )
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(0.5, 1.0, 1.0),
        (0.0, 1.0, 1.0),
    )
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(5.0 / 6.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
    )


def test_hsv_to_rgb_intermediate_hue_sectors():
    expected = [
        (1.0, 0.5, 0.0),
        (0.5, 1.0, 0.0),
        (0.0, 1.0, 0.5),
        (0.0, 0.5, 1.0),
        (0.5, 0.0, 1.0),
        (1.0, 0.0, 0.5),
    ]

    for sector, rgb in enumerate(expected):
        h = (sector + 1.0 / 12.0) / 6.0
        assert_rgb_approx(
            subject_colorsys.hsv_to_rgb(h, 1.0, 1.0),
            rgb,
        )


def test_hsv_to_rgb_zero_value():
    assert subject_colorsys.hsv_to_rgb(0.4, 1.0, 0.0) == (
        0.0, 0.0, 0.0
    )


def test_hsv_to_rgb_partial_saturation():
    result = subject_colorsys.hsv_to_rgb(0.0, 0.5, 0.8)

    assert_rgb_approx(result, (0.8, 0.6, 0.4))


def test_hsv_to_rgb_wraps_hue():
    expected = subject_colorsys.hsv_to_rgb(0.25, 1.0, 1.0)

    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(1.25, 1.0, 1.0),
        expected,
    )
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(-0.75, 1.0, 1.0),
        expected,
    )


def test_hsv_to_rgb_hue_at_one():
    assert_rgb_approx(
        subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
    )


def test_hsv_round_trip_for_rgb_colors():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.8, 0.7, 0.3),
    ]

    for rgb in colors:
        hsv = subject_colorsys.rgb_to_hsv(*rgb)
        reconstructed = subject_colorsys.hsv_to_rgb(*hsv)
        assert_rgb_approx(reconstructed, rgb)


# Error handling and argument validation

@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_conversion_functions_require_three_arguments(function):
    with pytest.raises(TypeError):
        function()

    with pytest.raises(TypeError):
        function(0.5, 0.5)

    with pytest.raises(TypeError):
        function(0.5, 0.5, 0.5, 0.5)


@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_conversion_functions_reject_non_numeric_inputs(function):
    with pytest.raises(TypeError):
        function("invalid", 0.5, 0.5)


def test_rgb_to_hls_zero_range_returns_achromatic_result():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert subject_colorsys.rgb_to_hls(value, value, value) == (
            0.0, value, 0.0
        )


def test_rgb_to_hsv_zero_range_returns_achromatic_result():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert subject_colorsys.rgb_to_hsv(value, value, value) == (
            0.0, 0.0, value
        )