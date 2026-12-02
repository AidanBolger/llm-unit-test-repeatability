#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_colorsys_.hls_to_rgb(h="J%B:m(}]", l=set(), s=True)


@pytest.mark.xfail(strict=True)
def test_1():
    subject_colorsys_.rgb_to_yiq(r=lambda *args, **kwargs: [], g=float, b={})


def test_2():
    subject_colorsys_.yiq_to_rgb(y=0.6235565819861433, i=-1500.95, q=-774)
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
    subject_colorsys_.hls_to_rgb(h="hsv_to_rgb", l=False, s=None)


@pytest.mark.xfail(strict=True)
def test_4():
    subject_colorsys_.hsv_to_rgb(
        h=tuple, s=["KIUVn\x0c<Px;"], v=b"\x1e\xb0\xa7G\xce\xcd"
    )


@pytest.mark.xfail(strict=True)
def test_5():
    var_16 = tuple
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(h=complex(1364.35109, 894.719), l=True, s=var_16)


@pytest.mark.xfail(strict=True)
def test_6():
    var_37 = 1259.03
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(h=var_37, l=var_37, s=var_37)
    subject_colorsys_.rgb_to_hls(
        r=b"q\xf6\x1bl/\x04\x10\xfc\xdff\xbcH",
        g=lambda *args, **kwargs: True,
        b=b"\x9e\x98\x9e/w\xdc\t\x80\xc6,",
    )


def test_7():
    subject_colorsys_.hls_to_rgb(h={-732, ";."}, l=None, s=False)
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
    var_37 = 1235.210454011228
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(h=var_37, l=var_37, s=var_37)
    var_50 = lambda *args, **kwargs: -2019
    subject_colorsys_.rgb_to_yiq(r=var_50, g=var_50, b=False)


def test_9():
    subject_colorsys_.yiq_to_rgb(y=True, i=True, q=True)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_10():
    var_37 = bool
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hsv_to_rgb(h=var_37, s=False, v=var_37)


@pytest.mark.xfail(strict=True)
def test_11():
    var_14 = subject_colorsys_.yiq_to_rgb(y=-4549, i=2, q=False)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hsv_to_rgb(h=var_14, s=var_14, v=float)
