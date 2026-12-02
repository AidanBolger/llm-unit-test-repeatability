import pytest

import subject_colorsys


TOL = 1e-12


def assert_rgb_close(actual, expected):
    assert actual == pytest.approx(expected, abs=TOL)


def test_module_exports():
    assert subject_colorsys.__all__ == [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ]


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.518, 0.336)),
        ((0.0, 1.0, 0.0), (0.59, -0.4366, -0.2419)),
        ((0.0, 0.0, 1.0), (0.11, -0.0814, -0.0941)),
        ((0.5, 0.5, 0.5), (0.5, 0.0, 0.0)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert subject_colorsys.rgb_to_yiq(*rgb) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("yiq", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((0.5, 1.0, 0.0), (1.0, 0.22521235370102166, 0.0)),
        ((0.5, -1.0, 0.0), (0.0, 0.7747876462989783, 1.0)),
        ((0.5, 0.0, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_yiq_to_rgb(yiq, expected):
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.1),
    ],
)
def test_yiq_round_trip(rgb):
    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    result = subject_colorsys.yiq_to_rgb(*yiq)
    assert_rgb_close(result, rgb)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.5, 0.0)),
        ((1.0, 0.0, 0.0), (0.0, 0.5, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 0.5, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 0.5, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 0.5, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 0.5, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 0.5, 1.0)),
        ((0.25, 0.25, 0.25), (0.0, 0.25, 0.0)),
    ],
)
def test_rgb_to_hls(rgb, expected):
    assert subject_colorsys.rgb_to_hls(*rgb) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.5, 0.0), (0.5, 0.5, 0.5)),
        ((0.0, 0.5, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 3.0, 0.5, 1.0), (0.0, 1.0, 0.0)),
        ((2.0 / 3.0, 0.5, 1.0), (0.0, 0.0, 1.0)),
        ((1.0 / 6.0, 0.5, 1.0), (1.0, 1.0, 0.0)),
        ((5.0 / 6.0, 0.5, 1.0), (1.0, 0.0, 1.0)),
        ((0.5, 0.5, 1.0), (0.0, 1.0, 1.0)),
    ],
)
def test_hls_to_rgb(hls, expected):
    assert_rgb_close(subject_colorsys.hls_to_rgb(*hls), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.1),
        (0.9, 0.8, 0.7),
    ],
)
def test_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    result = subject_colorsys.hls_to_rgb(*hls)
    assert_rgb_close(result, rgb)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.0, 0.5)),
        ((1.0, 0.0, 0.0), (0.0, 1.0, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 1.0, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 1.0, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 1.0, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 1.0, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 1.0, 1.0)),
        ((0.25, 0.25, 0.25), (0.0, 0.0, 0.25)),
    ],
)
def test_rgb_to_hsv(rgb, expected):
    assert subject_colorsys.rgb_to_hsv(*rgb) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 0.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.5), (0.5, 0.5, 0.5)),
        ((0.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 6.0, 1.0, 1.0), (1.0, 1.0, 0.0)),
        ((1.0 / 3.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((0.5, 1.0, 1.0), (0.0, 1.0, 1.0)),
        ((2.0 / 3.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((5.0 / 6.0, 1.0, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_hsv_to_rgb(hsv, expected):
    assert_rgb_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.1),
    ],
)
def test_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    result = subject_colorsys.hsv_to_rgb(*hsv)
    assert_rgb_close(result, rgb)


@pytest.mark.parametrize(
    ("hue", "expected"),
    [
        (0.0, (1.0, 0.0, 0.0)),
        (1.0 / 6.0, (1.0, 1.0, 0.0)),
        (1.0 / 3.0, (0.0, 1.0, 0.0)),
        (0.5, (0.0, 1.0, 1.0)),
        (2.0 / 3.0, (0.0, 0.0, 1.0)),
        (5.0 / 6.0, (1.0, 0.0, 1.0)),
        (1.0, (1.0, 0.0, 0.0)),
    ],
)
def test_hsv_all_six_hue_sectors(hue, expected):
    assert_rgb_close(subject_colorsys.hsv_to_rgb(hue, 1.0, 1.0), expected)


@pytest.mark.parametrize(
    "hue",
    [-2.0, -1.0, 0.0, 1.0, 2.0, 3.0],
)
def test_hls_hue_wraparound(hue):
    expected = subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    actual = subject_colorsys.hls_to_rgb(hue, 0.5, 1.0)
    assert_rgb_close(actual, expected)


@pytest.mark.parametrize(
    "hue",
    [-2.0, -1.0, 0.0, 1.0, 2.0, 3.0],
)
def test_hsv_hue_wraparound(hue):
    expected = subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0)
    actual = subject_colorsys.hsv_to_rgb(hue, 1.0, 1.0)
    assert_rgb_close(actual, expected)


@pytest.mark.parametrize(
    ("hue", "lightness", "saturation"),
    [
        (0.0, 0.0, 0.0),
        (0.5, 0.25, 0.0),
        (1.0, 0.5, 0.0),
        (0.75, 1.0, 0.0),
    ],
)
def test_hls_zero_saturation_returns_grayscale(
    hue, lightness, saturation
):
    assert subject_colorsys.hls_to_rgb(
        hue, lightness, saturation
    ) == (lightness, lightness, lightness)


@pytest.mark.parametrize(
    ("hue", "saturation", "value"),
    [
        (0.0, 0.0, 0.0),
        (0.5, 0.0, 0.25),
        (1.0, 0.0, 0.5),
        (0.75, 0.0, 1.0),
    ],
)
def test_hsv_zero_saturation_returns_grayscale(hue, saturation, value):
    assert subject_colorsys.hsv_to_rgb(
        hue, saturation, value
    ) == (value, value, value)


def test_hls_lightness_boundary_at_half():
    below = subject_colorsys.hls_to_rgb(0.0, 0.5, 0.5)
    above = subject_colorsys.hls_to_rgb(0.0, 0.5000001, 0.5)

    assert_rgb_close(below, (0.75, 0.25, 0.25))
    assert_rgb_close(above, (0.75000005, 0.25000005, 0.25000005))


def test_hls_saturation_at_full_lightness():
    assert subject_colorsys.hls_to_rgb(0.25, 1.0, 1.0) == (
        1.0,
        1.0,
        1.0,
    )


def test_hsv_zero_value():
    assert subject_colorsys.hsv_to_rgb(0.25, 1.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )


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
def test_conversion_functions_return_three_components(function):
    result = function(0.2, 0.4, 0.6)
    assert isinstance(result, tuple)
    assert len(result) == 3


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
        function(0.2, 0.4)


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
def test_conversion_functions_reject_extra_arguments(function):
    with pytest.raises(TypeError):
        function(0.2, 0.4, 0.6, 0.8)


def test_rgb_to_hls_black_and_white_boundaries():
    assert subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )
    assert subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0) == (
        0.0,
        1.0,
        0.0,
    )


def test_rgb_to_hsv_black_and_white_boundaries():
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )
    assert subject_colorsys.rgb_to_hsv(1.0, 1.0, 1.0) == (
        0.0,
        0.0,
        1.0,
    )


def test_hls_high_lightness_saturation_branch():
    result = subject_colorsys.rgb_to_hls(0.9, 0.8, 0.7)
    assert result == pytest.approx(
        (1.0 / 12.0, 0.8, 0.5)
    )


def test_hls_low_lightness_saturation_branch():
    result = subject_colorsys.rgb_to_hls(0.3, 0.1, 0.1)
    assert result == pytest.approx(
        (0.0, 0.2, 0.5)
    )


def test_yiq_to_rgb_clamps_all_components_to_unit_interval():
    result = subject_colorsys.yiq_to_rgb(0.5, 10.0, 10.0)

    assert all(0.0 <= component <= 1.0 for component in result)


def test_yiq_to_rgb_clamps_negative_components():
    result = subject_colorsys.yiq_to_rgb(0.5, -10.0, -10.0)

    assert all(0.0 <= component <= 1.0 for component in result)


def test_yiq_to_rgb_clamps_components_independently():
    result = subject_colorsys.yiq_to_rgb(0.5, 1.0, 0.0)

    assert result[0] == 1.0
    assert result[1] == pytest.approx(0.22521235370102166)
    assert result[2] == 0.0


def test_yiq_to_rgb_clamps_upper_boundary_exactly():
    assert subject_colorsys.yiq_to_rgb(2.0, 0.0, 0.0) == (
        1.0,
        1.0,
        1.0,
    )


def test_yiq_to_rgb_clamps_lower_boundary_exactly():
    assert subject_colorsys.yiq_to_rgb(-1.0, 0.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )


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
def test_conversion_functions_accept_integer_inputs(function):
    result = function(0, 0, 0)

    assert isinstance(result, tuple)
    assert len(result) == 3


def test_negative_rgb_components_are_processed_without_validation():
    result = subject_colorsys.rgb_to_yiq(-0.5, 0.0, 0.0)

    assert result == pytest.approx(
        (-0.15, -0.259, -0.168)
    )


def test_rgb_components_above_one_are_processed_without_validation():
    result = subject_colorsys.rgb_to_yiq(2.0, 2.0, 2.0)

    assert result == pytest.approx((2.0, 0.0, 0.0))


def test_hsv_to_rgb_negative_saturation_is_not_rejected():
    result = subject_colorsys.hsv_to_rgb(0.0, -1.0, 0.5)

    assert_rgb_close(result, (0.5, 1.0, 1.0))


def test_hls_to_rgb_negative_lightness_is_not_rejected():
    result = subject_colorsys.hls_to_rgb(0.0, -0.5, 1.0)

    assert_rgb_close(result, (0.0, -1.0, -1.0))