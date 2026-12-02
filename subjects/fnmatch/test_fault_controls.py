import pytest
import subject_fnmatch as subject


def test_fault_01():
    assert subject.fnmatchcase('a.txt', '[ab].txt')


def test_fault_02():
    assert subject.fnmatch('abc', 'a?c')


def test_fault_03():
    assert subject.filter(['a.txt', 'b.txt', 'c.py'], '*.txt') == ['a.txt', 'b.txt']
