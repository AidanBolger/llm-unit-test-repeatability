#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_string

subject_string_ = sys.modules["subject_string"]


def test_0():
    subject_string_.Template(template={"s": True, "01234567": 0, "pattern": -2465})


@pytest.mark.xfail(strict=True)
def test_1():
    subject_string_.Template.__init_subclass__()


def test_2():
    var_8 = subject_string_.Template(template="u|\tVYi-_$&S>Sxo\n")
    var_8.safe_substitute((1863, "raABCDEFGHIJKLMNOPQRSTUVWXYZr", True))


def test_3():
    var_0 = subject_string_.Formatter()
    var_0.vformat(format_string="$<>OFwxhNHmTE8", args=var_0, kwargs=float)


def test_4():
    var_3 = subject_string_.Formatter()
    with pytest.raises(ValueError):
        var_3.convert_field(value=False, conversion=var_3)


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = subject_string_.Formatter()
    var_0.format_field(value=var_0, format_spec=var_0)


@pytest.mark.xfail(strict=True)
def test_6():
    var_9 = subject_string_.Template(template=None)
    var_9.substitute()


def test_7():
    subject_string_.capwords(s="pB_\tPHQx\x0b~f}=By")


@pytest.mark.xfail(strict=True)
def test_8():
    var_3 = subject_string_.Formatter()
    var_3.get_value(key=(False,), args=var_3, kwargs=[False, 0, -1138.16])


def test_9():
    var_8 = subject_string_.Template(template="u|\tVYi-_$&S>Sxo\n")
    var_8.safe_substitute()


@pytest.mark.xfail(strict=True)
def test_10():
    var_24 = subject_string_.Template(template=None)
    var_24.substitute(b"\xd8")


@pytest.mark.xfail(strict=True)
def test_11():
    var_3 = subject_string_.Formatter()
    var_8 = int
    var_3.get_value(key=False, args=var_3, kwargs=var_8)


@pytest.mark.xfail(strict=True)
def test_12():
    var_3 = subject_string_.Formatter()
    var_3.format(None)


@pytest.mark.xfail(strict=True)
def test_13():
    subject_string_.capwords(
        s=b"\x97M\xc35\x92/\x99\xad\x96\xab{pJ\xee\x99'\xb1\x19",
        sep=complex(1243.968, -2035.99),
    )


def test_14():
    var_4 = subject_string_.Template(template="a.abcdefghijklmnopqrstuvwxyz.s.a")
    var_4.get_identifiers()


def test_15():
    var_8 = subject_string_.Template(template="u|\tVYi-_$&S>Sxo\n")
    var_8.get_identifiers()


def test_16():
    var_8 = subject_string_.Template(template="u|\tVYi-_$&S>Sxo\n")
    var_8.is_valid()


@pytest.mark.xfail(strict=True)
def test_17():
    var_8 = subject_string_.Template(template="u|\tVYi-_$&S>Sxo\n")
    var_8.substitute(
        {"ascii_uppercase": '){:zFQ}`w5+"v+fZj,', "ABCDEF": var_8, "r": var_8}
    )


def test_18():
    var_13 = subject_string_.Formatter()
    var_13.check_unused_args(
        used_args=b"$c\xc2\xbatt)\xe2\xaa_\xd6",
        args=complex(1539.0, 2217.0),
        kwargs=var_13,
    )
    var_15 = lambda *args, **kwargs: False
    var_13.convert_field(value=var_15, conversion=None)
