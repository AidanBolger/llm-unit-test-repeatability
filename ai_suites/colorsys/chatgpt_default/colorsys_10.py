import pytest

import subject_colorsys as colorsys


@pytest.mark.parametrize(
    ("rgb", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 1.0, 1.0), (1.0, 0.0, 0.0)),
        ((0.5, 0.5, 0.5), (0.5, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (0.30, 0.518, 0.212)),
        ((0.0, 1.0, 0.0), (0.59, -0.4366, -0.2439)),
        ((0.0, 0.0, 1.0), (0.11, -0.0814, 0.4559)),
    ],
)
def test_rgb_to_yiq(rgb, expected):
    assert colorsys.rgb_to_yiq(*rgb) == pytest.approx(expected)


def test_rgb_to_yiq_preserves_gray_as_zero_chrominance():
    assert colorsys.rgb_to_yiq(0.25, 0.25, 0.25) == pytest.approx(
        (0.25, 0.0, 0.0)
    )


@pytest.mark.parametrize(
    ("yiq", "expected"),
    [
        ((0.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((1.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((0.5, 0.0, 0.0), (0.5, 0.5, 0.5)),
        ((2.0, 0.0, 0.0), (1.0, 1.0, 1.0)),
        ((-1.0, 0.0, 0.0), (0.0, 0.0, 0.0)),
        ((0.0, 1.0, 0.0), (
            0.9468822170900693,
            0.0,
            0.0,
        )),
        ((0.0, -1.0, 0.0), (
            0.0,
            0.27478764629897834,
            1.0,
        )),
    ],
)
def test_yiq_to_rgb_and_clamping(yiq, expected):
    assert colorsys.yiq_to_rgb(*yiq) == pytest.approx(expected)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.6),
        (0.2, 0.2, 0.2),
    ],
)
def test_yiq_round_trip(rgb):
    yiq = colorsys.rgb_to_yiq(*rgb)
    result = colorsys.yiq_to_rgb(*yiq)
    assert result == pytest.approx(rgb, abs=1e-7)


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
    assert colorsys.rgb_to_hls(*rgb) == pytest.approx(expected)


def test_rgb_to_hls_uses_lower_lightness_saturation_formula():
    result = colorsys.rgb_to_hls(0.8, 0.2, 0.2)
    assert result == pytest.approx((0.0, 0.5, 0.6))


def test_rgb_to_hls_uses_upper_lightness_saturation_formula():
    result = colorsys.rgb_to_hls(0.9, 0.7, 0.7)
    assert result == pytest.approx((0.0, 0.8, 0.5))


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
        ((0.5, 0.5, 1.0), (0.0, 1.0, 1.0)),
        ((5.0 / 6.0, 0.5, 1.0), (1.0, 0.0, 1.0)),
    ],
)
def test_hls_to_rgb(hls, expected):
    assert colorsys.hls_to_rgb(*hls) == pytest.approx(expected)


def test_hls_to_rgb_uses_upper_lightness_formula():
    result = colorsys.hls_to_rgb(0.0, 0.8, 0.5)
    assert result == pytest.approx((0.9, 0.7, 0.7))


def test_hls_to_rgb_wraps_hue():
    assert colorsys.hls_to_rgb(1.0, 0.5, 1.0) == pytest.approx(
        colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    )
    assert colorsys.hls_to_rgb(-1.0, 0.5, 1.0) == pytest.approx(
        colorsys.hls_to_rgb(0.0, 0.5, 1.0)
    )


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.6),
        (0.2, 0.2, 0.2),
    ],
)
def test_hls_round_trip(rgb):
    hls = colorsys.rgb_to_hls(*rgb)
    result = colorsys.hls_to_rgb(*hls)
    assert result == pytest.approx(rgb, abs=1e-7)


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
    assert colorsys.rgb_to_hsv(*rgb) == pytest.approx(expected)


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
    assert colorsys.hsv_to_rgb(*hsv) == pytest.approx(expected)


def test_hsv_to_rgb_all_six_sectors():
    expected = [
        (1.0, 0.5, 0.0),
        (0.5, 1.0, 0.0),
        (0.0, 1.0, 0.5),
        (0.0, 0.5, 1.0),
        (0.5, 0.0, 1.0),
        (1.0, 0.0, 0.5),
    ]

    for sector, rgb in enumerate(expected):
        result = colorsys.hsv_to_rgb(
            (sector + 0.5) / 6.0, 1.0, 1.0
        )
        assert result == pytest.approx(rgb)


def test_hsv_to_rgb_wraps_hue():
    assert colorsys.hsv_to_rgb(1.0, 1.0, 1.0) == pytest.approx(
        colorsys.hsv_to_rgb(0.0, 1.0, 1.0)
    )
    assert colorsys.hsv_to_rgb(-1.0, 1.0, 1.0) == pytest.approx(
        colorsys.hsv_to_rgb(0.0, 1.0, 1.0)
    )


def test_hsv_to_rgb_preserves_value_for_zero_saturation():
    assert colorsys.hsv_to_rgb(0.75, 0.0, 0.25) == (0.25, 0.25, 0.25)


@pytest.mark.parametrize(
    "rgb",
    [
        (0.0, 0.0, 0.0),
        (1.0, 1.0, 1.0),
        (1.0, 0.0, 0.0),
        (0.0, 1.0, 0.0),
        (0.0, 0.0, 1.0),
        (1.0, 1.0, 0.0),
        (0.0, 1.0, 1.0),
        (1.0, 0.0, 1.0),
        (0.25, 0.5, 0.75),
        (0.8, 0.3, 0.6),
        (0.2, 0.2, 0.2),
    ],
)
def test_hsv_round_trip(rgb):
    hsv = colorsys.rgb_to_hsv(*rgb)
    result = colorsys.hsv_to_rgb(*hsv)
    assert result == pytest.approx(rgb, abs=1e-7)


def test_all_public_functions_are_exported():
    expected = {
        "rgb_to_yiq",
        "yiq_to_rgb",
        "rgb_to_hls",
        "hls_to_rgb",
        "rgb_to_hsv",
        "hsv_to_rgb",
    }
    assert set(colorsys.__all__) == expected


@pytest.mark.parametrize(
    "function",
    [
        colorsys.rgb_to_yiq,
        colorsys.yiq_to_rgb,
        colorsys.rgb_to_hls,
        colorsys.hls_to_rgb,
        colorsys.rgb_to_hsv,
        colorsys.hsv_to_rgb,
    ],
)
def test_conversion_functions_require_three_arguments(function):
    with pytest.raises(TypeError):
        function()

    with pytest.raises(TypeError):
        function(0.5, 0.5)

    with pytest.raises(TypeError):
        function(0.5, 0.5, 0.5, 0.5)


def test_rgb_to_hls_black_and_white_have_zero_saturation():
    assert colorsys.rgb_to_hls(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)
    assert colorsys.rgb_to_hls(1.0, 1.0, 1.0) == (0.0, 1.0, 0.0)


def test_rgb_to_hsv_black_and_white_have_zero_saturation():
    assert colorsys.rgb_to_hsv(0.0, 0.0, 0.0) == (0.0, 0.0, 0.0)
    assert colorsys.rgb_to_hsv(1.0, 1.0, 1.0) == (0.0, 0.0, 1.0)


def test_hls_to_rgb_zero_saturation_ignores_hue():
    expected = (0.4, 0.4, 0.4)
    assert colorsys.hls_to_rgb(0.0, 0.4, 0.0) == expected
    assert colorsys.hls_to_rgb(0.5, 0.4, 0.0) == expected
    assert colorsys.hls_to_rgb(1.0, 0.4, 0.0) == expected