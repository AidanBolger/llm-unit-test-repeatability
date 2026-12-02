import pytest

import subject_colorsys


def assert_rgb_close(actual, expected):
    assert actual == pytest.approx(expected, abs=1e-12)


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.518, 0.211)),
        ((0.0, 1.0, 0.0), (0.59, -0.4365, -0.2439)),
        ((0.0, 0.0, 1.0), (0.11, -0.0815, 0.0329)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert subject_colorsys.rgb_to_yiq(*rgb) == pytest.approx(expected)


def test_rgb_to_yiq_gray_has_zero_chrominance():
    assert subject_colorsys.rgb_to_yiq(0.5, 0.5, 0.5) == pytest.approx(
        (0.5, 0.0, 0.0)
    )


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
def test_yiq_to_rgb_and_clamping(yiq, expected):
    assert subject_colorsys.yiq_to_rgb(*yiq) == pytest.approx(expected)


def test_yiq_round_trip_for_primary_colors():
    for rgb in (
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.5, 0.5, 0.5),
    ):
        converted = subject_colorsys.rgb_to_yiq(*rgb)
        result = subject_colorsys.yiq_to_rgb(*converted)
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
        ((0.0, 1.0, 1.0), (0.5, 0.5, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 0.5, 1.0)),
    ],
)
def test_rgb_to_hls(rgb, expected):
    assert subject_colorsys.rgb_to_hls(*rgb) == pytest.approx(expected)


def test_rgb_to_hls_uses_upper_lightness_saturation_formula():
    result = subject_colorsys.rgb_to_hls(0.8, 0.6, 0.4)
    assert result == pytest.approx((1.0 / 12.0, 0.6, 0.5))


def test_rgb_to_hls_achromatic_boundary():
    assert subject_colorsys.rgb_to_hls(0.25, 0.25, 0.25) == (
        0.0,
        0.25,
        0.0,
    )


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.4, 0.0), (0.4, 0.4, 0.4)),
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


def test_hls_to_rgb_hue_wraparound():
    expected = subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    assert_rgb_close(subject_colorsys.hls_to_rgb(1.0, 0.5, 1.0), expected)
    assert_rgb_close(subject_colorsys.hls_to_rgb(-1.0, 0.5, 1.0), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.9, 0.7, 0.1),
        (0.3, 0.3, 0.8),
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
        ((0.0, 1.0, 1.0), (0.5, 1.0, 1.0)),
        ((1.0, 0.0, 1.0), (5.0 / 6.0, 1.0, 1.0)),
    ],
)
def test_rgb_to_hsv(rgb, expected):
    assert subject_colorsys.rgb_to_hsv(*rgb) == pytest.approx(expected)


def test_rgb_to_hsv_achromatic_colors():
    assert subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (
        0.0,
        0.0,
        0.0,
    )
    assert subject_colorsys.rgb_to_hsv(0.7, 0.7, 0.7) == (
        0.0,
        0.0,
        0.7,
    )


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 0.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.7, 0.0, 0.4), (0.4, 0.4, 0.4)),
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


def test_hsv_to_rgb_hue_wraparound():
    expected = subject_colorsys.hsv_to_rgb(0.0, 1.0, 0.8)
    assert_rgb_close(subject_colorsys.hsv_to_rgb(1.0, 1.0, 0.8), expected)
    assert_rgb_close(subject_colorsys.hsv_to_rgb(-1.0, 1.0, 0.8), expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (0.2, 0.4, 0.6),
        (0.9, 0.7, 0.1),
        (0.3, 0.3, 0.8),
    ],
)
def test_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    result = subject_colorsys.hsv_to_rgb(*hsv)
    assert_rgb_close(result, rgb)


def test_hsv_to_rgb_sector_boundaries():
    # Each sector boundary should produce the expected primary or secondary.
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(1.0 / 6.0, 1.0, 1.0),
        (1.0, 1.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(2.0 / 6.0, 1.0, 1.0),
        (0.0, 1.0, 0.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(3.0 / 6.0, 1.0, 1.0),
        (0.0, 1.0, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(4.0 / 6.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(5.0 / 6.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
    )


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
    "function_name",
    [
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    ],
)
def test_conversion_functions_return_three_components(function_name):
    function = getattr(subject_colorsys, function_name)
    result = function(0.2, 0.4, 0.6)
    assert isinstance(result, tuple)
    assert len(result) == 3


def test_conversion_functions_require_three_arguments():
    functions = [
        subject_colorsys.rgb_to_yiq,
        subject_colorsys.yiq_to_rgb,
        subject_colorsys.rgb_to_hls,
        subject_colorsys.hls_to_rgb,
        subject_colorsys.rgb_to_hsv,
        subject_colorsys.hsv_to_rgb,
    ]

    for function in functions:
        with pytest.raises(TypeError):
            function(0.5, 0.5)
        with pytest.raises(TypeError):
            function(0.5, 0.5, 0.5, 0.5)


def test_hls_to_rgb_zero_saturation_returns_gray_without_hue_effect():
    for hue in (-2.0, 0.0, 0.5, 1.0, 3.0):
        assert subject_colorsys.hls_to_rgb(hue, 0.35, 0.0) == (
            0.35,
            0.35,
            0.35,
        )


def test_hsv_to_rgb_zero_saturation_returns_gray_without_hue_effect():
    for hue in (-2.0, 0.0, 0.5, 1.0, 3.0):
        assert subject_colorsys.hsv_to_rgb(hue, 0.0, 0.65) == (
            0.65,
            0.65,
            0.65,
        )


def test_hls_to_rgb_lightness_branch_boundary():
    below = subject_colorsys.hls_to_rgb(0.0, 0.5, 0.5)
    above = subject_colorsys.hls_to_rgb(0.0, 0.500001, 0.5)

    assert_rgb_close(below, (0.75, 0.25, 0.25))
    assert_rgb_close(above, (0.7500005, 0.2500015, 0.2500015))


def test_rgb_to_hls_lightness_branch_boundary():
    below = subject_colorsys.rgb_to_hls(0.5, 0.0, 0.0)
    above = subject_colorsys.rgb_to_hls(0.500002, 0.0, 0.0)

    assert below == pytest.approx((0.0, 0.25, 1.0))
    assert above == pytest.approx((0.0, 0.250001, 1.0))