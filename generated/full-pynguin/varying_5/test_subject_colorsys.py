#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_colorsys_.hls_to_rgb(h=False, l={}, s=b"\x84\xdfw\xf4")


def test_1():
    subject_colorsys_.hsv_to_rgb(
        h=True, s=-2585.16, v=complex(2126.6511711, -43.0571412)
    )
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_2():
    subject_colorsys_.rgb_to_yiq(r=complex(525.8647977, -1487.818806), g=0.5, b=True)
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
def test_3():
    subject_colorsys_.hls_to_rgb(
        h="hsv_to_rgb.yiq_to_rgb.yiq_to_rgb.yiq_to_rgb", l=True, s=int
    )


@pytest.mark.xfail(strict=True)
def test_4():
    subject_colorsys_.hls_to_rgb(h=complex(-628.66, 666.73238), l=False, s=abs)


def test_5():
    subject_colorsys_.hsv_to_rgb(
        h=(-1355, False), s=False, v=complex(-1007.8459485, -1794.5)
    )
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_6():
    subject_colorsys_.hls_to_rgb(h={}, l=-2147.7, s=0)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
