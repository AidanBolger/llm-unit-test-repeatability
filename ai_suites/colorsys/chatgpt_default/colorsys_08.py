import pytest

import subject_colorsys


def assert_rgb_equal(actual, expected):
    assert actual == pytest.approx(expected, abs=1e-12)


def test_public_exports():
    assert subject_colorsys.__all__ == [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ]


def test_rgb_to_yiq_primary_colors():
    assert_rgb_equal(
        subject_colorsys.rgb_to_yiq(1.0, 0.0, 0.0),
        (0.3, 0.599, 0.213),
    )
    assert_rgb_equal(
        subject_colorsys.rgb_to_yiq(0.0, 1.0, 0.0),
        (0.59, -0.2773, -0.5251),
    )
    assert_rgb_equal(
        subject_colorsys.rgb_to_yiq(0.0, 0.0, 1.0),
        (0.11, -0.3211, 0.3121),
    )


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
        (0.2, 0.4, 0.6),
    ],
)
def test_rgb_yiq_round_trip(rgb):
    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    result = subject_colorsys.yiq_to_rgb(*yiq)
    assert_rgb_equal(result, rgb)


def test_yiq_to_rgb_clamps_negative_components():
    result = subject_colorsys.yiq_to_rgb(0.0, 0.0, 0.0)
    assert_rgb_equal(result, (0.0, 0.0, 0.0))


def test_yiq_to_rgb_clamps_components_above_one():
    result = subject_colorsys.yiq_to_rgb(1.0, 0.0, 0.0)
    assert_rgb_equal(result, (1.0, 1.0, 1.0))


def test_yiq_to_rgb_clamps_individual_components():
    result = subject_colorsys.yiq_to_rgb(0.5, 10.0, -10.0)
    assert all(0.0 <= component <= 1.0 for component in result)


def test_rgb_to_yiq_grayscale():
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        y, i, q = subject_colorsys.rgb_to_yiq(value, value, value)
        assert y == pytest.approx(value)
        assert i == pytest.approx(0.0)
        assert q == pytest.approx(0.0)


def test_rgb_to_hls_black():
    assert_rgb_equal(
        subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )


def test_rgb_to_hls_white():
    assert_rgb_equal(
        subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0),
        (0.0, 1.0, 0.0),
    )


@pytest.mark.parametrize(
    "rgb, expected",
    [
        ((1.0, 0.0, 0.0), (0.0, 0.5, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 0.5, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 0.5, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 0.5, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 0.5, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 0.5, 1.0)),
    ],
)
def test_rgb_to_hls_primary_and_secondary_colors(rgb, expected):
    assert_rgb_equal(subject_colorsys.rgb_to_hls(*rgb), expected)


@pytest.mark.parametrize(
    "value",
    [0.0, 0.1, 0.25, 0.5, 0.75, 1.0],
)
def test_rgb_to_hls_grayscale(value):
    assert_rgb_equal(
        subject_colorsys.rgb_to_hls(value, value, value),
        (0.0, value, 0.0),
    )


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
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.4, 0.2),
        (0.2, 0.4, 0.6),
    ],
)
def test_rgb_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    result = subject_colorsys.hls_to_rgb(*hls)
    assert_rgb_equal(result, rgb)


@pytest.mark.parametrize(
    "hue, expected",
    [
        (0.0, (1.0, 0.0, 0.0)),
        (1.0 / 6.0, (1.0, 1.0, 0.0)),
        (1.0 / 3.0, (0.0, 1.0, 0.0)),
        (0.5, (0.0, 1.0, 1.0)),
        (2.0 / 3.0, (0.0, 0.0, 1.0)),
        (5.0 / 6.0, (1.0, 0.0, 1.0)),
    ],
)
def test_hls_to_rgb_primary_and_secondary_colors(hue, expected):
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(hue, 0.5, 1.0),
        expected,
    )


@pytest.mark.parametrize(
    "hue",
    [0.0, 0.25, 0.5, 0.75, 1.0, -0.25, 1.25],
)
def test_hls_to_rgb_achromatic_colors_ignore_hue(hue):
    for luminance in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_rgb_equal(
            subject_colorsys.hls_to_rgb(hue, luminance, 0.0),
            (luminance, luminance, luminance),
        )


def test_hls_to_rgb_lower_luminance_branch():
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(0.0, 0.25, 1.0),
        (0.5, 0.0, 0.0),
    )


def test_hls_to_rgb_upper_luminance_branch():
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(0.0, 0.75, 1.0),
        (1.0, 0.5, 0.5),
    )


def test_hls_to_rgb_luminance_boundary():
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0),
        (1.0, 0.0, 0.0),
    )


def test_hls_to_rgb_wraps_hue():
    expected = subject_colorsys.hls_to_rgb(0.25, 0.5, 1.0)
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(1.25, 0.5, 1.0),
        expected,
    )
    assert_rgb_equal(
        subject_colorsys.hls_to_rgb(-0.75, 0.5, 1.0),
        expected,
    )


def test_rgb_to_hsv_black():
    assert_rgb_equal(
        subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0),
        (0.0, 0.0, 0.0),
    )


def test_rgb_to_hsv_white():
    assert_rgb_equal(
        subject_colorsys.rgb_to_hsv(1.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
    )


@pytest.mark.parametrize(
    "rgb, expected",
    [
        ((1.0, 0.0, 0.0), (0.0, 1.0, 1.0)),
        ((0.0, 1.0, 0.0), (1.0 / 3.0, 1.0, 1.0)),
        ((0.0, 0.0, 1.0), (2.0 / 3.0, 1.0, 1.0)),
        ((1.0, 1.0, 0.0), (1.0 / 6.0, 1.0, 1.0)),
        ((0.0, 1.0, 1.0), (0.5, 1.0, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 1.0, 1.0)),
    ],
)
def test_rgb_to_hsv_primary_and_secondary_colors(rgb, expected):
    assert_rgb_equal(subject_colorsys.rgb_to_hsv(*rgb), expected)


@pytest.mark.parametrize(
    "value",
    [0.0, 0.1, 0.25, 0.5, 0.75, 1.0],
)
def test_rgb_to_hsv_grayscale(value):
    assert_rgb_equal(
        subject_colorsys.rgb_to_hsv(value, value, value),
        (0.0, 0.0, value),
    )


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
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.4, 0.2),
        (0.2, 0.4, 0.6),
    ],
)
def test_rgb_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    result = subject_colorsys.hsv_to_rgb(*hsv)
    assert_rgb_equal(result, rgb)


@pytest.mark.parametrize(
    "hue, expected",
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
def test_hsv_to_rgb_six_sectors(hue, expected):
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(hue, 1.0, 1.0),
        expected,
    )


@pytest.mark.parametrize(
    "hue",
    [0.0, 0.25, 0.5, 0.75, 1.0, -0.25, 1.25],
)
def test_hsv_to_rgb_achromatic_colors_ignore_hue(hue):
    for value in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert_rgb_equal(
            subject_colorsys.hsv_to_rgb(hue, 0.0, value),
            (value, value, value),
        )


def test_hsv_to_rgb_zero_value():
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(0.4, 1.0, 0.0),
        (0.0, 0.0, 0.0),
    )


def test_hsv_to_rgb_partial_saturation():
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(0.0, 0.5, 1.0),
        (1.0, 0.5, 0.5),
    )


def test_hsv_to_rgb_partial_value():
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(0.0, 1.0, 0.5),
        (0.5, 0.0, 0.0),
    )


def test_hsv_to_rgb_wraps_hue():
    expected = subject_colorsys.hsv_to_rgb(0.25, 1.0, 1.0)
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(1.25, 1.0, 1.0),
        expected,
    )
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(-0.75, 1.0, 1.0),
        expected,
    )


def test_hsv_to_rgb_fractional_hue_within_sector():
    assert_rgb_equal(
        subject_colorsys.hsv_to_rgb(1.0 / 12.0, 1.0, 1.0),
        (1.0, 0.5, 0.0),
    )


def test_conversion_functions_do_not_mutate_inputs():
    rgb = [0.2, 0.4, 0.6]
    original = rgb.copy()

    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    hls = subject_colorsys.rgb_to_hls(*rgb)
    hsv = subject_colorsys.rgb_to_hsv(*rgb)

    assert rgb == original

    subject_colorsys.yiq_to_rgb(*yiq)
    subject_colorsys.hls_to_rgb(*hls)
    subject_colorsys.hsv_to_rgb(*hsv)

    assert rgb == original


def test_conversion_functions_return_three_components():
    rgb = (0.2, 0.4, 0.6)

    assert len(subject_colorsys.rgb_to_yiq(*rgb)) == 3
    assert len(subject_colorsys.rgb_to_hls(*rgb)) == 3
    assert len(subject_colorsys.rgb_to_hsv(*rgb)) == 3

    assert len(subject_colorsys.yiq_to_rgb(*subject_colorsys.rgb_to_yiq(*rgb))) == 3
    assert len(subject_colorsys.hls_to_rgb(*subject_colorsys.rgb_to_hls(*rgb))) == 3
    assert len(subject_colorsys.hsv_to_rgb(*subject_colorsys.rgb_to_hsv(*rgb))) == 3


def test_conversion_functions_return_tuples():
    rgb = (0.2, 0.4, 0.6)

    assert isinstance(subject_colorsys.rgb_to_yiq(*rgb), tuple)
    assert isinstance(subject_colorsys.rgb_to_hls(*rgb), tuple)
    assert isinstance(subject_colorsys.rgb_to_hsv(*rgb), tuple)

    assert isinstance(
        subject_colorsys.yiq_to_rgb(0.5, 0.0, 0.0),
        tuple,
    )
    assert isinstance(
        subject_colorsys.hls_to_rgb(0.5, 0.5, 0.5),
        tuple,
    )
    assert isinstance(
        subject_colorsys.hsv_to_rgb(0.5, 0.5, 0.5),
        tuple,
    )


@pytest.mark.parametrize(
    "function, arguments",
    [
        (subject_colorsys.rgb_to_yiq, (0.2, 0.4)),
        (subject_colorsys.rgb_to_hls, (0.2, 0.4)),
        (subject_colorsys.rgb_to_hsv, (0.2, 0.4)),
        (subject_colorsys.yiq_to_rgb, (0.2, 0.4)),
        (subject_colorsys.hls_to_rgb, (0.2, 0.4)),
        (subject_colorsys.hsv_to_rgb, (0.2, 0.4)),
    ],
)
def test_conversion_functions_reject_missing_arguments(function, arguments):
    with pytest.raises(TypeError):
        function(*arguments)


@pytest.mark.parametrize(
    "function, arguments",
    [
        (subject_colorsys.rgb_to_yiq, (0.2, 0.4, 0.6, 0.8)),
        (subject_colorsys.rgb_to_hls, (0.2, 0.4, 0.6, 0.8)),
        (subject_colorsys.rgb_to_hsv, (0.2, 0.4, 0.6, 0.8)),
        (subject_colorsys.yiq_to_rgb, (0.2, 0.4, 0.6, 0.8)),
        (subject_colorsys.hls_to_rgb, (0.2, 0.4, 0.6, 0.8)),
        (subject_colorsys.hsv_to_rgb, (0.2, 0.4, 0.6, 0.8)),
    ],
)
def test_conversion_functions_reject_extra_arguments(function, arguments):
    with pytest.raises(TypeError):
        function(*arguments)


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
def test_conversion_functions_reject_non_numeric_components(function):
    with pytest.raises(TypeError):
        function("invalid", 0.5, 0.5)