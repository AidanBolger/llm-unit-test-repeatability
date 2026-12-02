#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_string_.capwords(
        s="0123456789 01234567",
        sep={
            "abcdefghijklmnopqrstuvwxyz": "~\rLP:gcr1j",
            ")} |   # delimiter and a braced identifier\n              (?P<invalid>)             # Other ill-formed delimiter exprs\n            )\n            ": -2888,
            "ascii_lowercase": ")  |   # Escape sequence of two delimiters\n              (?P<named>.0123456789",
        },
    )


def test_1():
    subject_string_.Formatter()


@pytest.mark.xfail(strict=True)
def test_2():
    subject_string_.Template.__init_subclass__()


def test_3():
    var_0 = subject_string_.Template(template=":D==Ol V[\rXPFd>4*J4")
    var_0.substitute()
    var_0.is_valid()


def test_4():
    var_0 = subject_string_.Template(
        template="s-a-capwords(s [,sep]) -> string\n\n    Split the argument into words using split, capitalize each\n    word using capitalize, and join the capitalized words using\n    join.  If the optional second argument sep is absent or None,\n    runs of whitespace characters are replaced by a single space\n    and leading and trailing whitespace are removed, otherwise\n    sep is used to split and join the words.\n\n    :r"
    )
    var_0.safe_substitute(var_0)


def test_5():
    var_41 = subject_string_.Formatter()
    var_41.vformat(
        format_string="s-a-capwords(s [,sep]) -> string\n\n    Split the argument into words using split, capitalize each\n    word using capitalize, and join the capitalized words using\n    join.  If the optional second argument sep is absent or None,\n    runs of whitespace characters are replaced by a single space\n    and leading and trailing whitespace are removed, otherwise\n    sep is used to split and join the words.\n\n    ",
        args=[],
        kwargs={},
    )


def test_6():
    subject_string_.Template(template=True)


def test_7():
    var_7 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_7.convert_field(value=var_7, conversion=var_7)


@pytest.mark.xfail(strict=True)
def test_8():
    var_4 = subject_string_.Formatter()
    var_4.format(b"\xb7\xdd\x93\xaf")


def test_9():
    subject_string_.capwords(s="01234567")


def test_10():
    var_0 = subject_string_.Template(template=":D==Ol V[\rXPFd>4*J4")
    var_0.substitute(var_0)


def test_11():
    var_0 = subject_string_.Template(template=":D==Ol V[\rXPFd>4*J4")
    var_0.is_valid()


def test_12():
    var_0 = subject_string_.Template(template='5--f/8VYq,")+I')
    var_0.safe_substitute()


@pytest.mark.xfail(strict=True)
def test_13():
    var_7 = subject_string_.Formatter()
    var_8 = hash
    var_7.get_value(key=True, args=var_8, kwargs=var_8)


def test_14():
    var_5 = subject_string_.Template(template="r a")
    var_5.get_identifiers()


@pytest.mark.xfail(strict=True)
def test_15():
    var_6 = subject_string_.Template(template="zX2I]SJ|c>o")
    var_6.get_identifiers()
    var_7 = subject_string_.Formatter()
    var_7.format_field(value=None, format_spec=None)


@pytest.mark.xfail(strict=True)
def test_16():
    var_0 = subject_string_.Formatter()
    var_1 = lambda *args, **kwargs: True
    var_0.get_value(key=1888.68, args=var_1, kwargs=[])


def test_17():
    var_41 = subject_string_.Formatter()
    var_41.vformat(
        format_string="s-a-capwords(s [,sep]) -> string\n\n    Split the argument into words using split, capitalize each\n    word using capitalize, and join the capitalized words using\n    join.  If the optional second argument sep is absent or None,\n    runs of whitespace characters are replaced by a single space\n    and leading and trailing whitespace are removed, otherwise\n    sep is used to split and join the words.\n\n    ",
        args=[],
        kwargs={},
    )
    var_43 = dict
    var_41.convert_field(value=var_43, conversion=None)
