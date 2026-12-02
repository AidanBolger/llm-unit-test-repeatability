#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.capwords(s="s")


def test_1():
    subject_string_.Formatter()


@pytest.mark.xfail(strict=True)
def test_2():
    subject_string_.Template.__init_subclass__()


@pytest.mark.xfail(strict=True)
def test_3():
    var_14 = subject_string_.Template(template="`I_lZp^>")
    var_16 = subject_string_.Formatter()
    var_19 = var_14.get_identifiers()
    var_16.format_field(value=var_16, format_spec=var_19)


def test_4():
    var_31 = subject_string_.Formatter()
    var_32 = var_31.vformat(format_string="a:a:braced", args=var_31, kwargs=var_31)
    subject_string_.Template(template=var_32)


def test_5():
    var_22 = subject_string_.Template(template="ys>5g?CARg")
    var_22.safe_substitute(bool)


def test_6():
    var_14 = subject_string_.Template(template="`I_lZp^>")
    var_14.get_identifiers()
    var_14.safe_substitute()


def test_7():
    var_22 = subject_string_.Template(template=[])
    var_24 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_24.convert_field(value=var_22, conversion="xM?83z$a_:6a[6O%Yg)")


def test_8():
    subject_string_.Template(template=())


@pytest.mark.xfail(strict=True)
def test_9():
    var_22 = subject_string_.Template(template=subject_string_.Template)
    var_22.substitute(2)


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = subject_string_.Formatter()
    var_0.get_value(key=var_0, args=var_0, kwargs=var_0)


@pytest.mark.xfail(strict=True)
def test_11():
    subject_string_.capwords(s={-1924, 346.45}, sep=271.18)


def test_12():
    var_14 = subject_string_.Template(template="`I_lZp^>")
    var_14.get_identifiers()
    var_14.substitute()


@pytest.mark.xfail(strict=True)
def test_13():
    var_29 = subject_string_.Formatter()
    var_29.format(None)


def test_14():
    var_8 = subject_string_.Formatter()
    var_8.convert_field(value={}, conversion=None)
    subject_string_.Template(template=b"\xd6D")


@pytest.mark.xfail(strict=True)
def test_15():
    var_15 = subject_string_.Formatter()
    var_15.get_value(key=4505, args={}, kwargs=2011.96)


def test_16():
    var_22 = subject_string_.Template(template="ys>5g?CARg")
    var_22.is_valid()
