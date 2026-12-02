#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_fnmatch

subject_fnmatch_ = sys.modules["subject_fnmatch"]


def test_0():
    var_5 = subject_fnmatch_.translate(pat="Ú@÷@@\x97")
    assert var_5 == "(?s:Ú@÷@@\x97)\\Z"
    subject_fnmatch_.filter(names=var_5, pat=var_5)


def test_1():
    var_5 = subject_fnmatch_.translate(pat="a^Q#Vx^5<?7")
    assert var_5 == "(?s:a\\^Q\\#Vx\\^5<.7)\\Z"


def test_2():
    var_9 = subject_fnmatch_.translate(pat="*,^,\x11")
    assert var_9 == "(?s:.*,\\^,\x11)\\Z"
    var_12 = subject_fnmatch_.fnmatch(name=var_9, pat=var_9)
    assert var_12 is True


def test_3():
    var_5 = subject_fnmatch_.translate(pat={})
    assert var_5 == "(?s:)\\Z"


def test_4():
    var_9 = subject_fnmatch_.filter(names=(), pat=b"\xbd\xc5\x9fP\xd2$")
    var_10 = subject_fnmatch_.translate(pat=var_9)
    assert var_10 == "(?s:)\\Z"


def test_5():
    var_9 = subject_fnmatch_.translate(pat="*,^,\x11")
    assert var_9 == "(?s:.*,\\^,\x11)\\Z"


def test_6():
    var_5 = subject_fnmatch_.translate(pat="),],.*")
    assert var_5 == "(?s:\\),\\],\\..*)\\Z"


def test_7():
    var_5 = subject_fnmatch_.translate(pat=("%d\x0bs0*(,*o\\",))
    assert var_5 == "(?s:%d\\\x0bs0\\*\\(,\\*o\\\\)\\Z"
    var_11 = subject_fnmatch_.fnmatchcase(name="m7)", pat=var_5)
    assert var_11 is False


def test_8():
    var_5 = subject_fnmatch_.translate(pat="\\[")
    assert var_5 == "(?s:\\\\\\[)\\Z"


def test_9():
    var_5 = subject_fnmatch_.translate(pat="([&~|])")
    assert var_5 == "(?s:\\([\\&\\~\\|]\\))\\Z"


@pytest.mark.xfail(strict=True)
def test_10():
    var_5 = subject_fnmatch_.translate(pat="\\[")
    assert var_5 == "(?s:\\\\\\[)\\Z"
    subject_fnmatch_.fnmatchcase(
        name=b"\xfd\xac\x06i\xae\xe3\x8c97T8\x99\x1c\x08\x1a", pat=var_5
    )
