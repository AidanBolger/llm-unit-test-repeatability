import pytest
import subject_colorsys


def assert_rgb_close(actual, expected):
    assert actual == pytest.approx(expected, abs=1e-12)


def test_module_exports():
    assert subject_colorsys.__all__ == [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ]


def test_rgb_to_yiq_primary_colors():
    assert subject_colorsys.rgb_to_yiq(1.0, 0.0, 0.0) == pytest.approx(
        (0.30, 0.518, 0.144)
    )
    assert subject_colorsys.rgb_to_yiq(0.0, 1.0, 0.0) == pytest.approx(
        (0.59, -0.4365, -0.0576)
    )
    assert subject_colorsys.rgb_to_yiq(0.0, 0.0, 1.0) == pytest.approx(
        (0.11, -0.0815, -0.0864)
    )


def test_rgb_to_yiq_grayscale():
    assert_rgb_close(
        subject_colorsys.rgb_to_yiq(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.rgb_to_yiq(0.5, 0.5, 0.5),
        (0.5, 0.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.rgb_to_yiq(1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
    )


def test_rgb_to_yiq_intermediate_values():
    result = subject_colorsys.rgb_to_yiq(0.2, 0.4, 0.6)
    expected_y = 0.30 * 0.2 + 0.59 * 0.4 + 0.11 * 0.6
    expected_i = 0.74 * (0.2 - expected_y) - 0.27 * (0.6 - expected_y)
    expected_q = 0.48 * (0.2 - expected_y) + 0.41 * (0.6 - expected_y)
    assert_rgb_close(result, (expected_y, expected_i, expected_q))


def test_yiq_to_rgb_primary_grayscale_values():
    assert_rgb_close(
        subject_colorsys.yiq_to_rgb(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.yiq_to_rgb(0.5, 0.0, 0.0),
        (0.5, 0.5, 0.5),
    )
    assert_rgb_close(
        subject_colorsys.yiq_to_rgb(1.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
    )


def test_yiq_to_rgb_clamps_values_below_zero():
    assert subject_colorsys.yiq_to_rgb(-1.0, 0.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )


def test_yiq_to_rgb_clamps_values_above_one():
    assert subject_colorsys.yiq_to_rgb(2.0, 0.0, 0.0) == (
        1.0,
        1.0,
        1.0,
    )


def test_yiq_to_rgb_clamps_each_channel_independently():
    assert subject_colorsys.yiq_to_rgb(0.0, 2.0, 0.0) == (
        1.0,
        0.0,
        0.0,
    )
    assert subject_colorsys.yiq_to_rgb(0.0, -2.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )


def test_rgb_yiq_round_trip():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.75, 0.25, 0.5),
    ]

    for rgb in colors:
        yiq = subject_colorsys.rgb_to_yiq(*rgb)
        restored = subject_colorsys.yiq_to_rgb(*yiq)
        assert_rgb_close(restored, rgb)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.5, 0.0)),
        ((1.0, 0.0, 0.0), (0.0, 0.5, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 0.5, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 0.5, 1.0)),
    ],
)
def test_rgb_to_hls_known_colors(rgb, expected):
    assert_rgb_close(subject_colorsys.rgb_to_hls(*rgb), expected)


def test_rgb_to_hls_lightness_boundaries():
    assert_rgb_close(
        subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0),
        (0.0, 1.0, 0.0),
    )


def test_rgb_to_hls_low_lightness_saturation():
    result = subject_colorsys.rgb_to_hls(0.4, 0.2, 0.0)
    assert_rgb_close(result, (1.0 / 12.0, 0.2, 1.0))


def test_rgb_to_hls_high_lightness_saturation():
    result = subject_colorsys.rgb_to_hls(1.0, 0.8, 0.6)
    assert_rgb_close(result, (1.0 / 12.0, 0.8, 1.0))


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.5, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 3.0, 0.5, 1.0), (0.0, 1.0, 0.0)),
        ((2.0 / 3.0, 0.5, 1.0), (0.0, 0.0, 1.0)),
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.5, 0.0), (0.5, 0.5, 0.5)),
    ],
)
def test_hls_to_rgb_known_values(hls, expected):
    assert_rgb_close(subject_colorsys.hls_to_rgb(*hls), expected)


def test_hls_to_rgb_grayscale_ignores_hue():
    for hue in (-2.0, 0.0, 0.25, 0.75, 1.0, 2.0):
        assert_rgb_close(
            subject_colorsys.hls_to_rgb(hue, 0.4, 0.0),
            (0.4, 0.4, 0.4),
        )


def test_hls_to_rgb_wraps_hue():
    expected = subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(1.0, 0.5, 1.0),
        expected,
    )
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(2.0, 0.5, 1.0),
        expected,
    )


def test_hls_to_rgb_low_lightness_branch():
    result = subject_colorsys.hls_to_rgb(0.0, 0.25, 0.5)
    assert_rgb_close(result, (0.375, 0.125, 0.125))


def test_hls_to_rgb_high_lightness_branch():
    result = subject_colorsys.hls_to_rgb(0.0, 0.75, 0.5)
    assert_rgb_close(result, (0.875, 0.625, 0.625))


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.0, 0.5)),
        ((1.0, 0.0, 0.0), (0.0, 1.0, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 1.0, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 1.0, 1.0)),
    ],
)
def test_rgb_to_hsv_known_colors(rgb, expected):
    assert_rgb_close(subject_colorsys.rgb_to_hsv(*rgb), expected)


def test_rgb_to_hsv_grayscale():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_rgb_close(
            subject_colorsys.rgb_to_hsv(value, value, value),
            (0.0, 0.0, value),
        )


def test_rgb_to_hsv_intermediate_values():
    result = subject_colorsys.rgb_to_hsv(0.2, 0.4, 0.6)
    assert_rgb_close(result, (7.0 / 12.0, 2.0 / 3.0, 0.6))


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 6.0, 1.0, 1.0), (1.0, 1.0, 0.0)),
        ((1.0 / 3.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 1.0, 1.0), (0.0, 1.0, 1.0)),
        ((2.0 / 3.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((5.0 / 6.0, 1.0, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_hsv_to_rgb_all_six_sectors(hsv, expected):
    assert_rgb_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


def test_hsv_to_rgb_grayscale():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_rgb_close(
            subject_colorsys.hsv_to_rgb(0.5, 0.0, value),
            (value, value, value),
        )


def test_hsv_to_rgb_zero_value():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(0.25, 1.0, 0.0),
        (0.0, 0.0, 0.0),
    )


def test_hsv_to_rgb_intermediate_saturation_and_value():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(0.0, 0.5, 0.8),
        (0.8, 0.4, 0.4),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(1.0 / 3.0, 0.5, 0.8),
        (0.4, 0.8, 0.4),
    )


def test_hsv_to_rgb_hue_wrapping():
    expected = subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0)
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0),
        expected,
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(2.0, 1.0, 1.0),
        expected,
    )


def test_rgb_hls_round_trip():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.75, 0.25, 0.5),
        (0.1, 0.1, 0.9),
    ]

    for rgb in colors:
        hls = subject_colorsys.rgb_to_hls(*rgb)
        restored = subject_colorsys.hls_to_rgb(*hls)
        assert_rgb_close(restored, rgb)


def test_rgb_hsv_round_trip():
    colors = [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.75, 0.25, 0.5),
        (0.1, 0.1, 0.9),
    ]

    for rgb in colors:
        hsv = subject_colorsys.rgb_to_hsv(*rgb)
        restored = subject_colorsys.hsv_to_rgb(*hsv)
        assert_rgb_close(restored, rgb)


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
def test_conversion_functions_reject_missing_arguments(function):
    with pytest.raises(TypeError):
        function()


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
def test_conversion_functions_reject_too_few_arguments(function):
    with pytest.raises(TypeError):
        function(0.5, 0.5)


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
def test_conversion_functions_reject_too_many_arguments(function):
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
def test_conversion_functions_reject_non_numeric_arguments(function):
    with pytest.raises(TypeError):
        function("red", 0.5, 0.5)