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


@pytest.mark.xfail(strict=True)
def test_2():
    var_0 = subject_string_.Template(template=set())
    var_0.substitute()


@pytest.mark.xfail(strict=True)
def test_3():
    var_18 = subject_string_.Formatter()
    var_18.get_value(key=var_18, args=var_18, kwargs=var_18)


def test_4():
    subject_string_.Template(template=complex(946.683, -548.2))


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = subject_string_.Formatter()
    var_0.format_field(value=1032.95, format_spec=var_0)


def test_6():
    var_16 = subject_string_.Formatter()
    var_16.format("s")


@pytest.mark.xfail(strict=True)
def test_7():
    subject_string_.capwords(s=abs)


def test_8():
    var_7 = subject_string_.Template(template="- fotS")
    var_7.substitute([])


@pytest.mark.xfail(strict=True)
def test_9():
    var_2 = subject_string_.Formatter()
    subject_string_.capwords(s=var_2, sep=var_2)


@pytest.mark.xfail(strict=True)
def test_10():
    var_7 = subject_string_.Template(template=False)
    var_7.safe_substitute(var_7)


@pytest.mark.xfail(strict=True)
def test_11():
    var_7 = subject_string_.Template(template=4159.43)
    var_7.safe_substitute()


def test_12():
    var_16 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_16.convert_field(
            value=lambda *args, **kwargs: "idZkv?x! U#7>fR", conversion=var_16
        )


def test_13():
    var_7 = subject_string_.Template(template="- fotS")
    var_7.is_valid()


@pytest.mark.xfail(strict=True)
def test_14():
    var_11 = subject_string_.Formatter()
    var_11.get_value(key=True, args=(), kwargs=var_11)


def test_15():
    var_7 = subject_string_.Template(template="4[AZ:e?")
    var_7.get_identifiers()


def test_16():
    var_15 = subject_string_.Formatter()
    var_16 = subject_string_.Template
    var_15.convert_field(value=var_16, conversion=None)
