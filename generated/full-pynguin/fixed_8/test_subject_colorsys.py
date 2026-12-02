#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_colorsys

subject_colorsys_ = sys.modules["subject_colorsys"]


def test_0():
    subject_colorsys_.hls_to_rgb(h=False, l=-1359, s=1850.62)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_1():
    subject_colorsys_.hsv_to_rgb(h=-417.6, s=True, v=complex(1631.78, -2189.9558))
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
    subject_colorsys_.rgb_to_yiq(r="Bbg\x0boH].", g="*O/jPvET34", b=-1161)


def test_3():
    subject_colorsys_.hsv_to_rgb(h=bytes, s=False, v=b"\xd4\xda8\xa2?\x91\x0co(")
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
    var_13 = lambda *args, **kwargs: [2, -465.46]
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
    subject_colorsys_.hls_to_rgb(h=var_13, l={var_13, -578.14, -1009}, s=False)


def test_5():
    subject_colorsys_.yiq_to_rgb(y=True, i=-1464, q=0.27478764629897834)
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
    subject_colorsys_.hls_to_rgb(h=subject_colorsys_.rgb_to_hsv, l=True, s=953.95)


def test_7():
    subject_colorsys_.yiq_to_rgb(y=-4170, i=-2530.03, q=1002)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )


def test_8():
    subject_colorsys_.yiq_to_rgb(y=2926.79, i=0, q=0.59)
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
    subject_colorsys_.rgb_to_hls(r=2299.52, g=False, b=120.5)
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
    subject_colorsys_.yiq_to_rgb(y=-3109.61, i=True, q=-431)
    assert subject_colorsys_.ONE_THIRD == pytest.approx(
        0.3333333333333333, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.ONE_SIXTH == pytest.approx(
        0.16666666666666666, abs=0.01, rel=0.01
    )
    assert subject_colorsys_.TWO_THIRD == pytest.approx(
        0.6666666666666666, abs=0.01, rel=0.01
    )
