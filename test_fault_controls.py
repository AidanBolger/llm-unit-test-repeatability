from subject_colorsys import hls_to_rgb, rgb_to_hsv, yiq_to_rgb


def test_grayscale_hsv_saturation():
    assert rgb_to_hsv(0.5, 0.5, 0.5) == (0.0, 0.0, 0.5)


def test_grayscale_hls_to_rgb():
    assert hls_to_rgb(0.25, 0.5, 0.0) == (0.5, 0.5, 0.5)


def test_yiq_clamps_red():
    assert yiq_to_rgb(1.5, 0.0, 0.0) == (1.0, 1.0, 1.0)