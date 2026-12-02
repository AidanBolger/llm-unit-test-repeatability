import math

import pytest

import subject_colorsys


def assert_tuple_close(actual, expected, abs_tol=1e-12):
    assert len(actual) == len(expected)
    for actual_value, expected_value in zip(actual, expected):
        assert actual_value == pytest.approx(expected_value, abs=abs_tol)


def test_public_api():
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
        ((1.0, 0.0, 0.0), (0.30, 0.518, 0.210)),
        ((0.0, 1.0, 0.0), (0.59, -0.4366, -0.2423)),
        ((0.0, 0.0, 1.0), (0.11, -0.0814, 0.4523)),
        ((0.5, 0.5, 0.5), (0.5, 0.0, 0.0)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert_tuple_close(subject_colorsys.rgb_to_yiq(*rgb), expected)


@pytest.mark.parametrize(
    ("yiq", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((0.5, 1.0, 0.0), (1.0, 0.22521235370102166, 0.0)),
        ((0.5, -1.0, 0.0), (0.0, 0.7747876462989783, 1.0)),
        ((0.5, 0.0, 1.0), (1.0, 0.0, 1.0)),
        ((0.5, 0.0, -1.0), (0.0, 1.0, 0.0)),
    ],
)
def test_yiq_to_rgb(yiq, expected):
    assert_tuple_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (0.2, 0.4, 0.6),
        (0.9, 0.3, 0.1),
    ],
)
def test_yiq_round_trip(rgb):
    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    result = subject_colorsys.yiq_to_rgb(*yiq)
    assert_tuple_close(result, rgb)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 1.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.0, 0.5, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 0.5, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 0.5, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 0.5, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 0.5, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 0.5, 1.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.5, 0.0)),
        ((0.25, 0.5, 0.75), (7.0 / 12.0, 0.5, 0.5)),
    ],
)
def test_rgb_to_hls(rgb, expected):
    assert_tuple_close(subject_colorsys.rgb_to_hls(*rgb), expected)


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.0, 0.5, 0.0), (0.5, 0.5, 0.5)),
        ((0.0, 0.5, 1.0), (1.0, 0.0, 0.0)),
        ((1.0 / 3.0, 0.5, 1.0), (0.0, 1.0, 0.0)),
        ((2.0 / 3.0, 0.5, 1.0), (0.0, 0.0, 1.0)),
        ((1.0 / 6.0, 0.5, 1.0), (1.0, 1.0, 0.0)),
        ((5.0 / 6.0, 0.5, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_hls_to_rgb(hls, expected):
    assert_tuple_close(subject_colorsys.hls_to_rgb(*hls), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (0.2, 0.4, 0.6),
        (0.9, 0.3, 0.1),
        (0.1, 0.9, 0.4),
    ],
)
def test_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    result = subject_colorsys.hls_to_rgb(*hls)
    assert_tuple_close(result, rgb)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (0.0, 0.0, 1.0)),
        ((1.0, 0.0, 0.0), (0.0, 1.0, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 1.0, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 1.0, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 1.0, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 1.0, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 1.0, 1.0)),
        ((0.5, 0.5, 0.5), (0.0, 0.0, 0.5)),
        ((0.25, 0.5, 0.75), (7.0 / 12.0, 2.0 / 3.0, 0.75)),
    ],
)
def test_rgb_to_hsv(rgb, expected):
    assert_tuple_close(subject_colorsys.rgb_to_hsv(*rgb), expected)


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 0.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.0, 0.0, 0.5), (0.5, 0.5, 0.5)),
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
    assert_tuple_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.5, 0.5, 0.5),
        (0.2, 0.4, 0.6),
        (0.9, 0.3, 0.1),
        (0.1, 0.9, 0.4),
    ],
)
def test_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    result = subject_colorsys.hsv_to_rgb(*hsv)
    assert_tuple_close(result, rgb)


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
    assert_tuple_close(
        subject_colorsys.hsv_to_rgb(hue, 1.0, 1.0),
        expected,
    )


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
def test_hls_all_hue_sectors(hue, expected):
    assert_tuple_close(
        subject_colorsys.hls_to_rgb(hue, 0.5, 1.0),
        expected,
    )


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.25, 0.0), (0.25, 0.25, 0.25)),
        ((0.5, 0.75, 0.0), (0.75, 0.75, 0.75)),
        ((0.9, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.2, 1.0, 0.0), (1.0, 1.0, 1.0)),
    ],
)
def test_hls_achromatic_cases(hls, expected):
    assert_tuple_close(subject_colorsys.hls_to_rgb(*hls), expected)


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 0.0, 0.25), (0.25, 0.25, 0.25)),
        ((0.5, 0.0, 0.75), (0.75, 0.75, 0.75)),
        ((0.9, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.2, 0.0, 1.0), (1.0, 1.0, 1.0)),
    ],
)
def test_hsv_achromatic_cases(hsv, expected):
    assert_tuple_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


def test_hls_lightness_branch_boundary():
    below = subject_colorsys.hls_to_rgb(0.0, 0.5, 0.5)
    above = subject_colorsys.hls_to_rgb(0.0, 0.500001, 0.5)

    assert_tuple_close(below, (0.75, 0.25, 0.25))
    assert_tuple_close(above, (0.7500005, 0.2500015, 0.2500015))


def test_rgb_to_hls_lightness_branch():
    below = subject_colorsys.rgb_to_hls(0.8, 0.2, 0.2)
    above = subject_colorsys.rgb_to_hls(0.800002, 0.200002, 0.200002)

    assert below[1] == pytest.approx(0.5)
    assert above[1] > 0.5
    assert below[2] == pytest.approx(0.6)
    assert above[2] == pytest.approx(0.6)


@pytest.mark.parametrize(
    ("rgb", "expected_hue"),
    [
        ((1.0, 0.0, 0.0), 0.0),
        ((0.0, 1.0, 0.0), 1.0 / 3.0),
        ((0.0, 0.0, 1.0), 2.0 / 3.0),
    ],
)
def test_primary_color_hue_values(rgb, expected_hue):
    assert subject_colorsys.rgb_to_hls(*rgb)[0] == pytest.approx(expected_hue)
    assert subject_colorsys.rgb_to_hsv(*rgb)[0] == pytest.approx(expected_hue)


def test_hue_wraparound_for_hls():
    expected = subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    assert_tuple_close(subject_colorsys.hls_to_rgb(1.0, 0.5, 1.0), expected)
    assert_tuple_close(subject_colorsys.hls_to_rgb(-1.0, 0.5, 1.0), expected)


def test_hue_wraparound_for_hsv():
    expected = subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0)
    assert_tuple_close(subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0), expected)
    assert_tuple_close(subject_colorsys.hsv_to_rgb(-1.0, 1.0, 1.0), expected)


def test_hsv_fractional_sector_interpolation():
    assert_tuple_close(
        subject_colorsys.hsv_to_rgb(1.0 / 12.0, 1.0, 1.0),
        (1.0, 0.5, 0.0),
    )
    assert_tuple_close(
        subject_colorsys.hsv_to_rgb(1.0 / 4.0, 1.0, 1.0),
        (0.5, 1.0, 0.0),
    )


def test_hls_fractional_sector_interpolation():
    assert_tuple_close(
        subject_colorsys.hls_to_rgb(1.0 / 12.0, 0.5, 1.0),
        (1.0, 0.5, 0.0),
    )
    assert_tuple_close(
        subject_colorsys.hls_to_rgb(1.0 / 4.0, 0.5, 1.0),
        (0.5, 1.0, 0.0),
    )


@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_functions_return_three_component_tuples(function):
    result = function(0.2, 0.4, 0.6)
    assert isinstance(result, tuple)
    assert len(result) == 3
    assert all(isinstance(component, float) for component in result)


@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_functions_reject_missing_arguments(function):
    with pytest.raises(TypeError):
        function(0.5, 0.5)


@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_functions_reject_extra_arguments(function):
    with pytest.raises(TypeError):
        function(0.5, 0.5, 0.5, 0.5)


@pytest.mark.parametrize(
    "function",
    [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.hsv_to_rgb,
    ],
)
def test_functions_reject_non_numeric_components(function):
    with pytest.raises(TypeError):
        function("red", 0.5, 0.5)


def test_yiq_clamps_components_to_valid_rgb_range():
    result = subject_colorsys.yiq_to_rgb(0.5, 10.0, 10.0)
    assert len(result) == 3
    assert all(0.0 <= component <= 1.0 for component in result)

    result = subject_colorsys.yiq_to_rgb(0.5, -10.0, -10.0)
    assert len(result) == 3
    assert all(0.0 <= component <= 1.0 for component in result)


def test_yiq_clamps_each_component_independently():
    result = subject_colorsys.yiq_to_rgb(0.5, 1.0, 0.0)
    assert result[0] == 1.0
    assert result[1] == pytest.approx(0.22521235370102166)
    assert result[2] == 0.0


def test_hls_zero_saturation_ignores_hue():
    expected = (0.4, 0.4, 0.4)
    assert_tuple_close(subject_colorsys.hls_to_rgb(0.0, 0.4, 0.0), expected)
    assert_tuple_close(subject_colorsys.hls_to_rgb(0.5, 0.4, 0.0), expected)
    assert_tuple_close(subject_colorsys.hls_to_rgb(1.0, 0.4, 0.0), expected)


def test_hsv_zero_saturation_ignores_hue():
    expected = (0.4, 0.4, 0.4)
    assert_tuple_close(subject_colorsys.hsv_to_rgb(0.0, 0.0, 0.4), expected)
    assert_tuple_close(subject_colorsys.hsv_to_rgb(0.5, 0.0, 0.4), expected)
    assert_tuple_close(subject_colorsys.hsv_to_rgb(1.0, 0.0, 0.4), expected)


def test_black_rgb_conversions():
    assert_tuple_close(subject_colorsys.rgb_to_yiq(0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    assert_tuple_close(subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0), (0.0, 0.0, 0.0))
    assert_tuple_close(subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0), (0.0, 0.0, 0.0))


def test_white_rgb_conversions():
    assert_tuple_close(subject_colorsys.rgb_to_yiq(1.0, 1.0, 1.0), (1.0, 0.0, 0.0))
    assert_tuple_close(subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0), (0.0, 1.0, 0.0))
    assert_tuple_close(subject_colorsys.rgb_to_hsv(1.0, 1.0, 1.0), (0.0, 0.0, 1.0))


def test_hls_high_lightness_saturation_formula():
    result = subject_colorsys.rgb_to_hls(0.9, 0.7, 0.8)
    assert result[1] == pytest.approx(0.8)
    assert result[2] == pytest.approx(0.5)


def test_hls_low_lightness_saturation_formula():
    result = subject_colorsys.rgb_to_hls(0.3, 0.1, 0.2)
    assert result[1] == pytest.approx(0.2)
    assert result[2] == pytest.approx(0.5)


def test_hsv_saturation_formula():
    result = subject_colorsys.rgb_to_hsv(0.8, 0.4, 0.2)
    assert result[1] == pytest.approx(0.75)
    assert result[2] == pytest.approx(0.8)


def test_hsv_zero_value_and_nonzero_saturation():
    assert_tuple_close(
        subject_colorsys.hsv_to_rgb(0.5, 1.0, 0.0),
        (0.0, 0.0, 0.0),
    )


def test_negative_hue_wraparound():
    assert_tuple_close(
        subject_colorsys.hsv_to_rgb(-1.0 / 6.0, 1.0, 1.0),
        subject_colorsys.hsv_to_rgb(5.0 / 6.0, 1.0, 1.0),
    )


def test_hls_negative_hue_wraparound():
    assert_tuple_close(
        subject_colorsys.hls_to_rgb(-1.0 / 6.0, 0.5, 1.0),
        subject_colorsys.hls_to_rgb(5.0 / 6.0, 0.5, 1.0),
    )


def test_integer_inputs_are_accepted():
    assert_tuple_close(
        subject_colorsys.rgb_to_hls(1, 0, 0),
        (0.0, 0.5, 1.0),
    )
    assert_tuple_close(
        subject_colorsys.rgb_to_hsv(1, 0, 0),
        (0.0, 1.0, 1.0),
    )
    assert_tuple_close(
        subject_colorsys.rgb_to_yiq(1, 0, 0),
        (0.3, 0.518, 0.21),
    )


def test_out_of_range_hls_values_are_not_implicitly_clamped():
    result = subject_colorsys.hls_to_rgb(0.0, 0.5, 2.0)
    assert result[0] == pytest.approx(1.5)
    assert result[1] == pytest.approx(-0.5)
    assert result[2] == pytest.approx(-0.5)


def test_out_of_range_hsv_values_are_not_implicitly_clamped():
    result = subject_colorsys.hsv_to_rgb(0.0, 2.0, 1.0)
    assert_tuple_close(result, (1.0, -1.0, -1.0))


def test_rgb_to_hls_with_equal_channels():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_tuple_close(
            subject_colorsys.rgb_to_hls(value, value, value),
            (0.0, value, 0.0),
        )


def test_rgb_to_hsv_with_equal_channels():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_tuple_close(
            subject_colorsys.rgb_to_hsv(value, value, value),
            (0.0, 0.0, value),
        )


def test_rgb_to_yiq_linear_scaling():
    base = subject_colorsys.rgb_to_yiq(0.2, 0.4, 0.6)
    scaled = subject_colorsys.rgb_to_yiq(0.4, 0.8, 1.2)

    assert_tuple_close(
        scaled,
        tuple(component * 2.0 for component in base),
    )