#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Formatter()


def test_1():
    var_0 = subject_string_.Template(template="digitsaabraced")
    var_0.is_valid()


def test_2():
    var_0 = subject_string_.Formatter()
    var_1 = str
    var_0.vformat(format_string="fAa\rkyV$iTbsVI3R", args=var_1, kwargs=var_0)


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = subject_string_.Formatter()
    var_0.get_value(
        key={-2946.6, "?aVLb'}o6y", -3324.46}, args="C1ro f\t\nZv", kwargs=var_0
    )


def test_4():
    var_12 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_12.convert_field(value=var_12, conversion=1)


def test_5():
    subject_string_.Template(template="s digits s r")


def test_6():
    var_0 = subject_string_.Formatter()
    var_0.check_unused_args(used_args=(1, -1394, -177.55), args=var_0, kwargs=True)


def test_7():
    subject_string_.capwords(s="r")


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = subject_string_.Formatter()
    var_0.check_unused_args(used_args=var_0, args=[-1, 2298], kwargs=b"\x9c")
    var_8 = subject_string_.Formatter()
    var_9 = tuple
    var_8.get_value(key=3, args=b"\x03C7", kwargs=var_9)


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = subject_string_.Formatter()
    subject_string_.Template(template=0)
    var_0.format_field(value=complex(3268.759206, 1368.0), format_spec=2557)


@pytest.mark.xfail(strict=True)
def test_10():
    subject_string_.Template.__init_subclass__()


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = subject_string_.Template(
        template={"Unknown conversion specifier {0!s}": 1824.74}
    )
    var_0.substitute()


def test_12():
    var_0 = subject_string_.Template(template="%-&jI$fVq*}T")
    var_0.safe_substitute()


def test_13():
    var_0 = subject_string_.Template(template="digitsaabraced")
    var_0.get_identifiers()


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = subject_string_.Template(template="digitsaabraced")
    var_1 = var_0.is_valid()
    subject_string_.capwords(s=var_0, sep=var_1)


@pytest.mark.xfail(strict=True)
def test_15():
    var_54 = subject_string_.Formatter()
    var_60 = subject_string_.Formatter()
    var_54.format(var_60)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = subject_string_.Template(template="%-&jI$fVq*}T")
    var_0.safe_substitute(var_0)


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = subject_string_.Template(template=list)
    var_0.substitute({var_0, False, True})


def test_18():
    var_61 = subject_string_.Formatter()
    var_61.convert_field(value=[], conversion=None)


def test_19():
    var_0 = subject_string_.Template(template="%-&jI$fVq*}T")
    var_0.is_valid()


@pytest.mark.xfail(strict=True)
def test_20():
    var_0 = subject_string_.Template(template="%-&jI$fVq*}T")
    var_0.substitute()


def test_21():
    var_0 = subject_string_.Template(template="%-&jI$fVq*}T")
    var_0.get_identifiers()
