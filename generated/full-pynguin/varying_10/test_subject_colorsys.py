#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


def test_0():
    subject_colorsys_.yiq_to_rgb(y=True, i=6, q=-1276.22)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


@pytest.mark.xfail(strict=True)
def test_1():
    subject_colorsys_.hls_to_rgb(h=set(), l=485.91, s={})


def test_2():
    subject_colorsys_.hsv_to_rgb(h=-2552.47, s=91.39, v=2)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_3():
    subject_colorsys_.rgb_to_yiq(r=71, g=3, b=True)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_4():
    subject_colorsys_.rgb_to_hsv(r=2789.28, g=True, b=1953)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_5():
    subject_colorsys_.hsv_to_rgb(h=str, s=False, v=complex(4708.015, 892.0))
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_24 = subject_colorsys_.hls_to_rgb(h=["\tZ", -1908.63, True], l=6, s=False)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_39 = lambda *args, **kwargs: "V^e\req7\rp%_ppEu"
    subject_colorsys_.yiq_to_rgb(y=var_24, i=var_39, q={})


@pytest.mark.xfail(strict=True)
def test_7():
    var_31 = set
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(h=var_31, l=-606, s=var_31)


def test_8():
    subject_colorsys_.rgb_to_hsv(r=False, g=1375, b=1773.0)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_9():
    var_30 = 4
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.yiq_to_rgb(y=var_30, i=var_30, q=var_30)


def test_10():
    var_30 = 1581
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.rgb_to_hls(r=True, g=var_30, b=var_30)


def test_11():
    var_30 = 0
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.rgb_to_hls(r=True, g=var_30, b=var_30)


@pytest.mark.xfail(strict=True)
def test_12():
    var_30 = 29
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_48 = subject_colorsys_.rgb_to_hls(r=var_30, g=var_30, b=var_30)
    var_54 = lambda *args, **kwargs: 20
    subject_colorsys_.rgb_to_hsv(r=var_48, g=None, b=var_54)


def test_13():
    var_30 = 4
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.rgb_to_hls(r=True, g=var_30, b=var_30)
    subject_colorsys_.rgb_to_hsv(r=var_30, g=var_30, b=var_30)


@pytest.mark.xfail(strict=True)
def test_14():
    var_30 = -1
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_64 = subject_colorsys_.yiq_to_rgb(y=var_30, i=var_30, q=var_30)
    var_65 = '|X0<.xC\rQ2ic1n[|.hsv_to_rgbodz.!,d"-k;yiq_to_rgb'
    subject_colorsys_.hsv_to_rgb(h=var_65, s=var_30, v=var_64)
