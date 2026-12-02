#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Template(template=None)


@pytest.mark.xfail(strict=True)
def test_1():
    var_0 = subject_string_.Template(template=267.35)
    var_0.substitute(-2211)


@pytest.mark.xfail(strict=True)
def test_2():
    var_27 = subject_string_.Template(template="VQF@-\x0ceF;F$f.")
    var_27.substitute()


def test_3():
    subject_string_.Template(template=-1965)
    var_13 = subject_string_.Formatter()
    var_13.format("s")


def test_4():
    var_9 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_9.convert_field(value=var_9, conversion=var_9)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = subject_string_.Formatter()
    var_0.format_field(value=var_0, format_spec=var_0)


@pytest.mark.xfail(strict=True)
def test_6():
    subject_string_.Template.__init_subclass__()


@pytest.mark.xfail(strict=True)
def test_7():
    var_9 = subject_string_.Formatter()
    var_9.get_value(key=var_9, args=set(), kwargs=b"(\xd5\xf1")


def test_8():
    subject_string_.capwords(s="|7")


def test_9():
    var_18 = subject_string_.Template(template="VQF@-\x0ceF;F$f.")
    var_18.is_valid()


def test_10():
    var_18 = subject_string_.Template(template="VQF@-\x0ceF;F$f.")
    var_18.get_identifiers()


def test_11():
    var_9 = subject_string_.Formatter()
    var_9.check_unused_args(used_args=set(), args=var_9, kwargs=var_9)


def test_12():
    var_0 = subject_string_.Template(template="2u\x0cEh8'#`>=25\n")
    var_0.safe_substitute(True)


def test_13():
    var_18 = subject_string_.Template(template="VQF@-\x0ceF;F$f.")
    var_18.safe_substitute()


@pytest.mark.xfail(strict=True)
def test_14():
    subject_string_.capwords(
        s=b"\xc8Hy\xcd(3Jf\xed.\xfe\xee\xc7^C_", sep=lambda *args, **kwargs: True
    )


def test_15():
    var_0 = subject_string_.Template(template=complex(-292.0, -2052.90822))
    var_1 = subject_string_.Formatter()
    var_2 = var_1.check_unused_args(used_args=True, args=None, kwargs=var_0)
    var_5 = subject_string_.Formatter()
    var_38 = lambda *args, **kwargs: []
    var_5.convert_field(value=var_38, conversion=var_2)


@pytest.mark.xfail(strict=True)
def test_16():
    var_9 = subject_string_.Formatter()
    var_9.get_value(key=False, args="N", kwargs=var_9)
    var_13 = subject_string_.Template
    var_9.get_value(key=-1008.83, args={}, kwargs=var_13)


@pytest.mark.xfail(strict=True)
def test_17():
    var_27 = subject_string_.Template(template="VQF@-\x0ceF;F$f.")
    var_28 = subject_string_.Formatter()
    var_27.substitute(var_28)


@pytest.mark.xfail(strict=True)
def test_18():
    var_30 = complex
    var_32 = subject_string_.Template(template=[])
    var_32.safe_substitute(
        var_30,
        **{"Formatter": -802.97, "Unrecognized named group in pattern": -2553.66}
    )
