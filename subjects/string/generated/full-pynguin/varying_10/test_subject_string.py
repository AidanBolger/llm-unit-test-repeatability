#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Template(template=set())


def test_1():
    var_0 = subject_string_.Template(template="T tc\r]")
    var_0.safe_substitute(float)


def test_2():
    var_19 = subject_string_.Formatter()
    var_19.vformat(format_string="hexdigits a r", args=object, kwargs=var_19)


@pytest.mark.xfail(strict=True)
def test_3():
    var_34 = subject_string_.Formatter()
    var_34.get_value(key=var_34, args=dict, kwargs=complex(-4830.8, -1451.57))


def test_4():
    var_27 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_27.convert_field(value=var_27, conversion=set())


def test_5():
    subject_string_.capwords(
        s="capwords,A collection of string constants.\n\nPublic module variables:\n\nwhitespace -- a string containing all ASCII whitespace\nascii_lowercase -- a string containing all ASCII lowercase letters\nascii_uppercase -- a string containing all ASCII uppercase letters\nascii_letters -- a string containing all ASCII letters\ndigits -- a string containing all ASCII decimal digits\nhexdigits -- a string containing all ASCII hexadecimal digits\noctdigits -- a string containing all ASCII octal digits\npunctuation -- a string containing all ASCII punctuation characters\nprintable -- a string containing all ASCII characters considered printable\n\n"
    )


@pytest.mark.xfail(strict=True)
def test_6():
    subject_string_.Template.__init_subclass__()


@pytest.mark.xfail(strict=True)
def test_7():
    var_1 = subject_string_.Formatter()
    var_1.format_field(value=var_1, format_spec=var_1)


@pytest.mark.xfail(strict=True)
def test_8():
    var_0 = subject_string_.Template(template=set())
    var_0.safe_substitute()


def test_9():
    var_19 = subject_string_.Formatter()
    var_19.format("onCsk*+F-MV \t\n\r\x0b\x0c-digits")


@pytest.mark.xfail(strict=True)
def test_10():
    var_39 = subject_string_.Template(template=-5712)
    var_39.substitute()


@pytest.mark.xfail(strict=True)
def test_11():
    subject_string_.capwords(s=["}O", -228], sep={"escaped": -261.16, "abcdef": 1037})


@pytest.mark.xfail(strict=True)
def test_12():
    var_32 = subject_string_.Template(template=-1024.9)
    var_32.substitute(var_32)


def test_13():
    var_0 = subject_string_.Template(template="T tc\r]")
    var_0.is_valid()


@pytest.mark.xfail(strict=True)
def test_14():
    var_38 = subject_string_.Formatter()
    var_38.get_value(key=1, args=bool, kwargs=lambda *args, **kwargs: "s")


def test_15():
    var_0 = subject_string_.Template(template="aNYf\rI{jB{")
    var_0.get_identifiers()


@pytest.mark.xfail(strict=True)
def test_16():
    var_34 = subject_string_.Formatter()
    var_34.convert_field(value=298.71, conversion=None)
    var_38 = subject_string_.Formatter()
    var_38.get_value(key=var_38, args=dict, kwargs=complex(-4830.8, -1451.57))
