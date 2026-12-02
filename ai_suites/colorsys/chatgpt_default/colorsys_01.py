import pytest

import subject_colorsys


def assert_rgb_close(actual, expected):
    assert len(actual) == 3
    assert actual == pytest.approx(expected, abs=1e-12)


def assert_color_close(actual, expected):
    assert len(actual) == 3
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


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.518, 0.144)),
        ((0.0, 1.0, 0.0), (0.59, -0.4365, -0.2411)),
        ((0.0, 0.0, 1.0), (0.11, -0.0815, 0.0971)),
        ((0.5, 0.5, 0.5), (0.5, 0.0, 0.0)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert_color_close(subject_colorsys.rgb_to_yiq(*rgb), expected)


@pytest.mark.parametrize(
    ("yiq", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((0.0, -1.0, 0.0), (0.0, 0.27478764629897834, 1.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.3644787254863586, 1.0)),
    ],
)
def test_yiq_to_rgb(yiq, expected):
    assert_rgb_close(subject_colorsys.yiq_to_rgb(*yiq), expected)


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
        (0.25, 0.5, 0.75),
        (0.8, 0.2, 0.4),
        (0.3, 0.3, 0.3),
    ],
)
def test_yiq_round_trip(rgb):
    yiq = subject_colorsys.rgb_to_yiq(*rgb)
    converted = subject_colorsys.yiq_to_rgb(*yiq)
    assert_rgb_close(converted, rgb)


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
    assert_color_close(subject_colorsys.rgb_to_hls(*rgb), expected)


@pytest.mark.parametrize(
    ("hls", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.5, 1.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.0, 0.5, 0.0), (0.5, 0.5, 0.5)),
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
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (1.0, 0.0, 1.0),
        (0.0, 1.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.2, 0.4),
        (0.3, 0.3, 0.3),
    ],
)
def test_hls_round_trip(rgb):
    hls = subject_colorsys.rgb_to_hls(*rgb)
    converted = subject_colorsys.hls_to_rgb(*hls)
    assert_rgb_close(converted, rgb)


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
    assert_color_close(subject_colorsys.rgb_to_hsv(*rgb), expected)


@pytest.mark.parametrize(
    ("hsv", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.5, 0.0, 1.0), (1.0, 1.0, 1.0)),
        ((0.25, 0.0, 0.5), (0.5, 0.5, 0.5)),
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
        (0.25, 0.5, 0.75),
        (0.8, 0.2, 0.4),
        (0.3, 0.3, 0.3),
    ],
)
def test_hsv_round_trip(rgb):
    hsv = subject_colorsys.rgb_to_hsv(*rgb)
    converted = subject_colorsys.hsv_to_rgb(*hsv)
    assert_rgb_close(converted, rgb)


def test_hls_gray_ignores_hue():
    assert_rgb_close(subject_colorsys.hls_to_rgb(0.25, 0.4, 0.0), (0.4, 0.4, 0.4))
    assert_rgb_close(subject_colorsys.hls_to_rgb(0.75, 0.4, 0.0), (0.4, 0.4, 0.4))


def test_hsv_gray_ignores_hue():
    assert_rgb_close(subject_colorsys.hsv_to_rgb(0.25, 0.0, 0.4), (0.4, 0.4, 0.4))
    assert_rgb_close(subject_colorsys.hsv_to_rgb(0.75, 0.0, 0.4), (0.4, 0.4, 0.4))


def test_hls_hue_wraparound():
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(1.0, 0.5, 1.0),
        subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.hls_to_rgb(-1.0, 0.5, 1.0),
        subject_colorsys.hls_to_rgb(0.0, 0.5, 1.0),
    )


def test_hsv_hue_wraparound():
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0),
        subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0),
    )
    assert_rgb_close(
        subject_colorsys.hsv_to_rgb(0.0, 1.0, 1.0),
        subject_colorsys.hsv_to_rgb(1.0, 1.0, 1.0),
    )


def test_hls_lightness_boundary():
    assert_rgb_close(subject_colorsys.hls_to_rgb(0.0, 0.0, 1.0), (0.0, 0.0, 0.0))
    assert_rgb_close(subject_colorsys.hls_to_rgb(0.0, 1.0, 1.0), (1.0, 1.0, 1.0))


def test_hsv_value_boundary():
    assert_rgb_close(subject_colorsys.hsv_to_rgb(0.0, 1.0, 0.0), (0.0, 0.0, 0.0))
    assert_rgb_close(subject_colorsys.hsv_to_rgb(0.5, 1.0, 1.0), (0.0, 1.0, 1.0))


def test_hls_high_lightness_saturation():
    result = subject_colorsys.rgb_to_hls(0.9, 0.8, 0.7)
    assert result == pytest.approx((1.0 / 12.0, 0.8, 0.5))


def test_hls_low_lightness_saturation():
    result = subject_colorsys.rgb_to_hls(0.3, 0.2, 0.1)
    assert result == pytest.approx((1.0 / 12.0, 0.2, 0.5))


def test_yiq_to_rgb_clamps_lower_bound():
    assert_rgb_close(subject_colorsys.yiq_to_rgb(-1.0, 0.0, 0.0), (0.0, 0.0, 0.0))


def test_yiq_to_rgb_clamps_upper_bound():
    assert_rgb_close(subject_colorsys.yiq_to_rgb(2.0, 0.0, 0.0), (1.0, 1.0, 1.0))


def test_yiq_to_rgb_clamps_components_independently():
    result = subject_colorsys.yiq_to_rgb(0.5, 2.0, -2.0)
    assert all(0.0 <= component <= 1.0 for component in result)
    assert result[0] == 1.0
    assert result[1] == 1.0
    assert result[2] == 0.0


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
def test_functions_return_three_components(function):
    result = function(0.2, 0.4, 0.6)
    assert isinstance(result, tuple)
    assert len(result) == 3
    assert all(isinstance(component, float) for component in result)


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
def test_functions_require_three_arguments(function):
    with pytest.raises(TypeError):
        function()

    with pytest.raises(TypeError):
        function(0.5)

    with pytest.raises(TypeError):
        function(0.1, 0.2)

    with pytest.raises(TypeError):
        function(0.1, 0.2, 0.3, 0.4)


def test_rgb_to_hls_black_boundary():
    assert_color_close(subject_colorsys.rgb_to_hls(0.0, 0.0, 0.0), (0.0, 0.0, 0.0))


def test_rgb_to_hsv_black_boundary():
    assert_color_close(subject_colorsys.rgb_to_hsv(0.0, 0.0, 0.0), (0.0, 0.0, 0.0))


def test_rgb_to_hls_white_boundary():
    assert_color_close(subject_colorsys.rgb_to_hls(1.0, 1.0, 1.0), (0.0, 1.0, 0.0))


def test_rgb_to_hsv_white_boundary():
    assert_color_close(subject_colorsys.rgb_to_hsv(1.0, 1.0, 1.0), (0.0, 0.0, 1.0))


def test_hsv_sector_boundaries():
    expected = [
        (1.0, 0.0, 0.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
        (1.0, 0.0, 1.0),
    ]
    for index, color in enumerate(expected):
        result = subject_colorsys.hsv_to_rgb(index / 6.0, 1.0, 1.0)
        assert_rgb_close(result, color)


def test_hls_sector_boundaries():
    expected = [
        (1.0, 0.0, 0.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (0.0, 0.0, 1.0),
        (1.0, 0.0, 1.0),
    ]
    for index, color in enumerate(expected):
        result = subject_colorsys.hls_to_rgb(index / 6.0, 0.5, 1.0)
        assert_rgb_close(result, color)