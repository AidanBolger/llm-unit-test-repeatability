import pytest
import subject_colorsys


def assert_rgb_close(actual, expected):
    assert actual == pytest.approx(expected, abs=1e-12)


def test_public_api():
    expected = [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ]
    assert subject_colorsys.__all__ == expected


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.74 * 0.70 + 0.27 * 0.11, 0.48 * 0.70 - 0.41 * 0.11)),
        ((0.0, 1.0, 0.0), (0.59, -0.27 * (0.11 - 0.59) - 0.74 * 0.59, 0.48 * (0.0 - 0.59) + 0.41 * (0.11 - 0.59))),
        ((0.0, 0.0, 1.0), (0.11, 0.74 * (0.0 - 0.11) - 0.27 * 0.89, 0.48 * (0.0 - 0.11) + 0.41 * 0.89)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert_rgb_close(subject_colorsys.rgb_to_yiq(*rgb), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.2, 0.4),
    ],
)
def test_rgb_yiq_round_trip(rgb):
    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    converted = subject_colorsys.yiq_to_rgb(*yiq)
    assert_rgb_close(converted, rgb)


@pytest.mark.parametrize(
    ("yiq", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((-1.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((2.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
    ],
)
def test_yiq_to_rgb_clamping(yiq, expected):
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


def test_yiq_to_rgb_independent_channel_clamping():
    assert subject_colorsys.yiq_to_rgb(0.5, 2.0, 0.0) == pytest.approx(
        (1.0, 0.0, 0.0)
    )
    assert subject_colorsys.yiq_to_rgb(0.5, -2.0, 0.0) == pytest.approx(
        (0.0, 1.0, 1.0)
    )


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
    ],
)
def test_rgb_to_hls(rgb, expected):
    assert_rgb_close(subject_colorsys.rgb_to_hls(*rgb), expected)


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
    ],
)
def test_rgb_to_hsv(rgb, expected):
    assert_rgb_close(subject_colorsys.rgb_to_hsv(*rgb), expected)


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
        (0.9, 0.3, 0.6),
    ],
)
def test_rgb_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    converted = subject_colorsys.hls_to_rgb(*hls)
    assert_rgb_close(converted, rgb)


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
        (0.9, 0.3, 0.6),
    ],
)
def test_rgb_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    converted = subject_colorsys.hsv_to_rgb(*hsv)
    assert_rgb_close(converted, rgb)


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
        ((0.5, 0.5, 1.0), (0.0, 1.0, 1.0)),
        ((5.0 / 6.0, 0.5, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_hls_to_rgb(hls, expected):
    assert_rgb_close(subject_colorsys.hls_to_rgb(*hls), expected)


def test_hls_to_rgb_achromatic_ignores_hue():
    assert subject_colorsys.hls_to_rgb(0.75, 0.4, 0.0) == (0.4, 0.4, 0.4)


def test_hls_to_rgb_lightness_boundaries():
    assert subject_colorsys.hls_to_rgb(0.0, 0.0, 1.0) == (0.0, 0.0, 0.0)
    assert subject_colorsys.hls_to_rgb(0.0, 1.0, 1.0) == (1.0, 1.0, 1.0)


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
    ],
)
def test_hsv_to_rgb(hsv, expected):
    assert_rgb_close(subject_colorsys.hsv_to_rgb(*hsv), expected)


def test_hsv_to_rgb_achromatic_ignores_hue():
    assert subject_colorsys.hsv_to_rgb(0.75, 0.0, 0.4) == (0.4, 0.4, 0.4)


def test_hsv_to_rgb_wraps_hue():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0),
        subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(-1.0 / 6.0, 1.0, 1.0),
        subject_colorsys.hsv_to_rgb(5.0 / 6.0, 1.0, 1.0),
    )


@pytest.mark.parametrize(
    "hue",
    [0.0, 1.0 / 6.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 5.0 / 6.0, 1.0],
)
def test_hls_to_rgb_hue_periodicity(hue):
    expected = subject_colorsys.hls_to_rgb(hue, 0.4, 0.8)
    actual = subject_colorsys.hls_to_rgb(hue + 2.0, 0.4, 0.8)
    assert_rgb_close(actual, expected)


@pytest.mark.parametrize(
    "hue",
    [0.0, 1.0 / 6.0, 1.0 / 3.0, 0.5, 2.0 / 3.0, 5.0 / 6.0, 1.0],
)
def test_hsv_to_rgb_hue_periodicity(hue):
    expected = subject_colorsys.hsv_to_rgb(hue, 0.8, 0.7)
    actual = subject_colorsys.hsv_to_rgb(hue + 2.0, 0.8, 0.7)
    assert_rgb_close(actual, expected)


def test_rgb_to_hls_saturation_branch_at_lightness_half():
    below = subject_colorsys.rgb_to_hls(0.8, 0.2, 0.2)
    at = subject_colorsys.rgb_to_hls(1.0, 0.0, 0.0)
    above = subject_colorsys.rgb_to_hls(0.8, 0.6, 0.6)

    assert below[2] == pytest.approx(0.6 / 1.0)
    assert at[2] == pytest.approx(1.0)
    assert above[2] == pytest.approx(0.5)


def test_rgb_to_hsv_black_and_gray():
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)
    assert subject_colorsys.rgb_to_hsv(0.4, 0.4, 0.4) == (0.0, 0.0, 0.4)


def test_rgb_to_hls_black_and_gray():
    assert subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)
    assert subject_colorsys.rgb_to_hls(0.4, 0.4, 0.4) == (0.0, 0.4, 0.0)


def test_conversion_functions_return_tuples():
    results = [
        subject_colorsys.rgb_to_yiq(0.2, 0.4, 0.6),
        subject_colorsys.yiq_to_rgb(0.5, 0.1, 0.1),
        subject_colorsys.rgb_to_hls(0.2, 0.4, 0.6),
        subject_colorsys.hls_to_rgb(0.5, 0.5, 0.5),
        subject_colorsys.rgb_to_hsv(0.2, 0.4, 0.6),
        subject_colorsys.hsv_to_rgb(0.5, 0.5, 0.5),
    ]
    assert all(isinstance(result, tuple) for result in results)
    assert all(len(result) == 3 for result in results)


def test_conversion_functions_accept_integer_components():
    assert_rgb_close(
        subject_colorsys.rgb_to_hsv(1, 0, 0),
        (0.0, 1.0, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.rgb_to_hls(1, 0, 0),
        (0.0, 0.5, 1.0),
    )


def test_invalid_rgb_to_hls_all_equal_out_of_range():
    assert subject_colorsys.rgb_to_hls(2.0, 2.0, 2.0) == (0.0, 2.0, 0.0)


def test_rgb_to_hls_zero_sum_raises_for_nonuniform_negative_inputs():
    with pytest.raises(ZeroDivisionError):
        subject_colorsys.rgb_to_hls(-1.0, 0.0, 0.0)


def test_rgb_to_hsv_zero_max_avoids_division_by_zero():
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)


def test_hsv_to_rgb_negative_hue():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(-1.0 / 6.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
    )


def test_hsv_to_rgb_out_of_range_saturation_and_value_are_not_clamped():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(0.0, 2.0, 1.0),
        (1.0, -1.0, -1.0),
    )


def test_hls_to_rgb_out_of_range_lightness_and_saturation_are_not_clamped():
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(0.0, 0.5, 2.0),
        (1.5, -0.5, -0.5),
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
def test_conversion_functions_require_three_arguments(function):
    with pytest.raises(TypeError):
        function()
    with pytest.raises(TypeError):
        function(0.0, 0.0)
    with pytest.raises(TypeError):
        function(0.0, 0.0, 0.0, 0.0)