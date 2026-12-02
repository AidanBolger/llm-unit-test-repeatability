#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_colorsys_.hls_to_rgb(h=abs, l=-1523.48, s=[])


def test_1():
    subject_colorsys_.hsv_to_rgb(h=1, s=True, v=complex(-24.3222041, -1904.434))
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
def test_2():
    subject_colorsys_.rgb_to_yiq(
        r={True, False, "`obrD_7FL`yn\t,l*"}, g=set(), b=complex
    )


def test_3():
    subject_colorsys_.hls_to_rgb(h='\\"0gUL n', l={}, s=False)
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
def test_4():
    subject_colorsys_.hls_to_rgb(h=False, l=True, s=(-337, True))


def test_5():
    subject_colorsys_.hsv_to_rgb(h=False, s=False, v=[92.86, "ljf\n1m'6", "C8H"])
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
    subject_colorsys_.hsv_to_rgb(h=-1348.33, s=-170, v=-612)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_7():
    subject_colorsys_.rgb_to_hsv(r=-950.02, g=-5986.45, b=True)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
