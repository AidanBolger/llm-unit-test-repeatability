#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_colorsys_.hls_to_rgb(h=complex(-619.0, -514.5), l=1871, s=None)


def test_1():
    subject_colorsys_.rgb_to_yiq(r=True, g=complex(1072.492941, 449.4609309), b=3166)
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
    subject_colorsys_.hsv_to_rgb(h=-1130.58, s=complex(-1554.6152, 1893.6), v=1768)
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
    var_6 = tuple
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(
        h=complex(-2261.6598102, 5954.4567088), l=var_6, s=False
    )


@pytest.mark.xfail(strict=True)
def test_4():
    var_7 = subject_colorsys_.hsv_to_rgb(
        h=-1265.8, s=-864.71, v=complex(3075.4, -4684.35637)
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
    var_14 = lambda *args, **kwargs: True
    subject_colorsys_.hls_to_rgb(h=var_7, l=-1052.32, s=var_14)


def test_5():
    subject_colorsys_.hsv_to_rgb(h=lambda *args, **kwargs: [], s=False, v=repr)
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
    subject_colorsys_.rgb_to_hls(r=-1861.58, g=True, b=1002.01)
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
    subject_colorsys_.hsv_to_rgb(h=-1265.8, s=-864.71, v=complex(3075.4, -4684.35637))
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
def test_8():
    subject_colorsys_.rgb_to_hsv(r=0.6356910791873801, g=-1097.51, b=True)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    var_18 = lambda *args, **kwargs: "at~"
    subject_colorsys_.rgb_to_hsv(r=complex(1766.7, 4210.49), g=var_18, b=var_18)
