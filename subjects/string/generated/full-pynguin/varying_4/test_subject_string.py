#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Formatter()


@pytest.mark.xfail(strict=True)
def test_1():
    var_13 = subject_string_.Template(template=-1210)
    var_13.substitute(var_13)


def test_2():
    var_7 = subject_string_.Formatter()
    var_7.vformat(format_string="L\x0b/(@Hx", args=var_7, kwargs=var_7)


def test_3():
    var_12 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_12.convert_field(value={895.98, -1170}, conversion=())


def test_4():
    subject_string_.Template(template=-531.09)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = subject_string_.Formatter()
    var_1 = str
    var_0.format_field(value=True, format_spec=var_1)


@pytest.mark.xfail(strict=True)
def test_6():
    var_28 = subject_string_.Formatter()
    var_31 = subject_string_.Template(template=var_28)
    var_31.substitute()


@pytest.mark.xfail(strict=True)
def test_7():
    subject_string_.capwords(s=-265)


@pytest.mark.xfail(strict=True)
def test_8():
    subject_string_.Template.__init_subclass__()


@pytest.mark.xfail(strict=True)
def test_9():
    var_23 = subject_string_.Template(template=subject_string_.Template)
    var_23.safe_substitute(var_23)


def test_10():
    var_9 = subject_string_.Formatter()
    var_9.check_unused_args(used_args=None, args=var_9, kwargs=var_9)


@pytest.mark.xfail(strict=True)
def test_11():
    var_18 = subject_string_.Formatter()
    var_18.get_value(key=(), args=2705, kwargs=subject_string_.Template)


@pytest.mark.xfail(strict=True)
def test_12():
    var_18 = subject_string_.Formatter()
    var_18.format([])


@pytest.mark.xfail(strict=True)
def test_13():
    var_1 = subject_string_.Template
    subject_string_.capwords(s=var_1, sep=var_1)


@pytest.mark.xfail(strict=True)
def test_14():
    var_27 = subject_string_.Template(template=subject_string_.capwords)
    var_27.safe_substitute()


@pytest.mark.xfail(strict=True)
def test_15():
    var_18 = subject_string_.Formatter()
    var_18.get_value(key=1, args=2432, kwargs=set())


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = subject_string_.Formatter()
    var_1 = object
    var_0.convert_field(value=var_1, conversion=None)
    var_0.parse(format_string="Ca=9VfzARo;$")
    var_0.get_value(key=None, args=var_1, kwargs=[1319, -1369])


def test_17():
    var_13 = subject_string_.Template(template='~WysBC!&&&idJ"\r4')
    var_13.is_valid()


def test_18():
    var_9 = subject_string_.Template(template="){[el}H")
    var_9.get_identifiers()
