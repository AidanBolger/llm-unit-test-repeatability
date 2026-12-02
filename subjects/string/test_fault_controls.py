import pytest
import subject_string as subject


def test_fault_01():
    assert subject.capwords('red-blue', '-') == 'Red-Blue'


def test_fault_02():
    assert subject.Template('$x').substitute({'x': 'old'}, x='new') == 'new'


def test_fault_03():
    assert subject.Template('$x $y').safe_substitute(x='hi') == 'hi $y'
