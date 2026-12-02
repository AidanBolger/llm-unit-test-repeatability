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
    var_48 = subject_string_.Template(template='"Bvk')
    var_48.is_valid()
    var_48.safe_substitute()


@pytest.mark.xfail(strict=True)
def test_3():
    var_35 = subject_string_.Formatter()
    var_35.format(var_35)


def test_4():
    var_35 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_35.convert_field(value=complex(-1063.401, -1169.220129), conversion=var_35)


def test_5():
    subject_string_.Template(template=2054.58)


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = subject_string_.Formatter()
    var_42 = subject_string_.Template(template="a")
    var_44 = float
    var_42.substitute(var_44)
    var_9 = lambda *args, **kwargs: []
    var_13 = subject_string_.Formatter()
    var_0.vformat(format_string="UUFFudIT%0lUP", args=(), kwargs=var_0)
    var_13.vformat(
        format_string="Unknown conversion specifier {0!s}", args=var_9, kwargs=var_9
    )


@pytest.mark.xfail(strict=True)
def test_7():
    subject_string_.capwords(s=complex(-1278.26355, 1262.643))


@pytest.mark.xfail(strict=True)
def test_8():
    var_26 = subject_string_.Template(template=False)
    var_26.substitute()


@pytest.mark.xfail(strict=True)
def test_9():
    var_10 = subject_string_.Formatter()
    var_10.get_value(key=var_10, args=var_10, kwargs=[True, False, 2])


@pytest.mark.xfail(strict=True)
def test_10():
    var_48 = subject_string_.Template(template="s,0,Q,")
    var_48.get_identifiers()
    var_50 = var_48.is_valid()
    var_51 = subject_string_.Formatter()
    var_51.format_field(value=[], format_spec=var_50)


@pytest.mark.xfail(strict=True)
def test_11():
    subject_string_.capwords(
        s=subject_string_.Formatter, sep={"s": "n#-$,L%\t#e-IQphO"}
    )


def test_12():
    var_51 = subject_string_.Template(template="a")
    var_51.substitute(b"\x19\x95gT\xf1M`\x93&\x03I\xf37.\xba\x8b")


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = subject_string_.capwords
    var_45 = subject_string_.Formatter()
    var_45.vformat(
        format_string="Unknown conversion specifier {0!s}", args=var_0, kwargs=var_0
    )


def test_14():
    var_48 = subject_string_.Template(template="s,0,Q,")
    var_48.get_identifiers()


@pytest.mark.xfail(strict=True)
def test_15():
    var_49 = subject_string_.Template(template=lambda *args, **kwargs: 1401)
    var_49.safe_substitute(b" \x03\xfcS\x91\xe5wU")


@pytest.mark.xfail(strict=True)
def test_16():
    var_57 = subject_string_.Template(template=set())
    var_57.substitute(
        var_57, **{" \t\n\r\x0b\x0c": False, "invalid": 1366.98, "invalid": 2}
    )


def test_17():
    var_48 = subject_string_.Template(template='"Bvk')
    var_48.is_valid()


@pytest.mark.xfail(strict=True)
def test_18():
    var_0 = subject_string_.Formatter()
    var_1 = bool
    var_0.convert_field(value=var_1, conversion=None)
    var_0.get_value(key=b"\xf1\xb9I\xe6E\xe0", args=var_1, kwargs=var_0)
