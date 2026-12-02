import pytest
import subject_textwrap as subject


def test_fault_01():
    assert subject.wrap('abcdef', width=3) == ['abc', 'def']


def test_fault_02():
    assert subject.dedent('    a\n  b') == '  a\nb'


def test_fault_03():
    assert subject.indent('a\n  \nb\n', '> ') == '> a\n  \n> b\n'
