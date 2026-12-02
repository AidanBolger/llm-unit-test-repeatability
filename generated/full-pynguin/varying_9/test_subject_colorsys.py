#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


def test_0():
    subject_colorsys_.yiq_to_rgb(y=False, i=True, q=1621)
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
    subject_colorsys_.hls_to_rgb(h=complex(1212.520753, -2098.65289), l=b"\x8f", s={})


@pytest.mark.xfail(strict=True)
def test_2():
    subject_colorsys_.hsv_to_rgb(
        h="),J6F/",
        s={
            "b|YR,$#y\x0c": -15.29,
            "rgb_to_hls": False,
            "yiq_to_rgb": "yiq_to_rgb hls_to_rgb rgb_to_hls yiq_to_rgb.rgb_to_hsv.hsv_to_rgb.? \x0cs(l/",
        },
        v={"rgb_to_hsv": False},
    )


@pytest.mark.xfail(strict=True)
def test_3():
    subject_colorsys_.rgb_to_yiq(r=set(), g=2, b="fRh\n.%@/)A8Q~S\tR=c,")


def test_4():
    subject_colorsys_.hsv_to_rgb(h=subject_colorsys_.rgb_to_hls, s=False, v=None)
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
def test_5():
    subject_colorsys_.hls_to_rgb(
        h="? \x0cs(l/ b|YR,$#y\x0c #%c rgb_to_hls", l=-1882.24, s=True
    )


def test_6():
    subject_colorsys_.rgb_to_hsv(r=-1489, g=-1239, b=-1051)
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
def test_7():
    str
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_72 = dict
    subject_colorsys_.hls_to_rgb(h=var_72, l=151.4, s=var_72)


def test_8():
    subject_colorsys_.yiq_to_rgb(y=True, i=-1119.47, q=False)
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
def test_9():
    subject_colorsys_.hsv_to_rgb(h=1441, s=complex(-861.8079, -1724.3023149), v=1866.89)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_79 = int
    subject_colorsys_.hsv_to_rgb(h=var_79, s=1503.5, v="`Yf<O`L*")
