#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Formatter()


@pytest.mark.xfail(strict=True)
def test_1():
    subject_string_.Template.__init_subclass__()


def test_2():
    var_7 = subject_string_.Template(template="a")
    var_16 = subject_string_.Formatter
    var_7.substitute(var_16)


def test_3():
    var_7 = subject_string_.Template(template="a")
    var_7.get_identifiers()
    var_7.safe_substitute()


def test_4():
    var_7 = subject_string_.Template(template='+ Z}Wy"5f\\xQF')
    var_7.is_valid()


def test_5():
    var_15 = subject_string_.Formatter()
    var_15.vformat(
        format_string="",
        args=(-807, True, 2),
        kwargs=b"\xc9\xd7\xc9\x1d\xc6\xf7\xf9\xd6\xf0\x9e",
    )


@pytest.mark.xfail(strict=True)
def test_6():
    var_5 = subject_string_.Formatter()
    var_5.get_value(
        key=var_5,
        args=var_5,
        kwargs=b"\x1d\x88\xa8\xdd\x10\x04\xe2\x075Gkq\x05\xbf\xaf\xb1\xcc\xa3",
    )


def test_7():
    subject_string_.Template(template=3488)


@pytest.mark.xfail(strict=True)
def test_8():
    var_27 = subject_string_.Formatter()
    var_27.format(var_27)


@pytest.mark.xfail(strict=True)
def test_9():
    var_0 = subject_string_.Formatter()
    var_10 = subject_string_.Template(template="GOGhf|(0HB")
    var_10.safe_substitute()
    var_0.format_field(value=-438.75, format_spec=var_0)


@pytest.mark.xfail(strict=True)
def test_10():
    var_0 = subject_string_.Formatter()
    subject_string_.capwords(s=var_0, sep=var_0)


def test_11():
    var_17 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_17.convert_field(value=[], conversion=set())


@pytest.mark.xfail(strict=True)
def test_12():
    subject_string_.capwords(s=True)


def test_13():
    var_7 = subject_string_.Template(template="a")
    var_7.substitute()
    var_7.get_identifiers()


def test_14():
    var_7 = subject_string_.Template(template="a")
    var_7.get_identifiers()


@pytest.mark.xfail(strict=True)
def test_15():
    var_18 = subject_string_.Template(template=complex(613.508, -1436.09293))
    var_18.safe_substitute(complex(2954.74, -165.394))


def test_16():
    var_3 = subject_string_.Formatter()
    var_3.convert_field(value=var_3, conversion=None)


@pytest.mark.xfail(strict=True)
def test_17():
    var_35 = subject_string_.Formatter()
    var_35.get_value(key=-1163, args=var_35, kwargs=())


def test_18():
    var_14 = subject_string_.Formatter()
    var_14.vformat(format_string="y|k3?A!DBI|#El", args=tuple, kwargs=var_14)
