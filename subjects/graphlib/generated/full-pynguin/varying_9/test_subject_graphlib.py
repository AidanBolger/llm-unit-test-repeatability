#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={" was already marked done": "successors"}
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()


def test_1():
    var_2 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_2, subject_graphlib_.TopologicalSorter)


def test_2():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(var_0)


def test_3():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.get_ready()


@pytest.mark.xfail(strict=True)
def test_5():
    var_0 = str
    var_1 = subject_graphlib_._NodeInfo(node=var_0)
    assert isinstance(var_1, subject_graphlib_._NodeInfo)
    var_2 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_2, subject_graphlib_.TopologicalSorter)
    var_2.__bool__()


def test_6():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={" was already marked done": "successors"}
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done()
    var_49 = var_0.__bool__()
    assert var_49 is True
    subject_graphlib_._NodeInfo(node="@*JDrIXwEOY")


def test_7():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done()
    var_9 = var_0.is_active()
    assert var_9 is False
    with pytest.raises(ValueError):
        var_0.add(var_0)


def test_8():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_27 = abs
    var_0.add(var_27, *b"\x19}K\x14\xd1\xee\xcd\xb2\x93\x14#\xd3R\xa5\xbc\xa3w\xa5")
    var_0.prepare()
    with pytest.raises(ValueError):
        var_0.prepare()


def test_9():
    var_23 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_23, subject_graphlib_.TopologicalSorter)
    var_24 = var_23.static_order()
    var_23.done(*var_24)


def test_10():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.done()


def test_11():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done()


def test_12():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={" was already marked done": "successors"}
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_44 = var_0.static_order()
    var_45 = next(var_44)
    assert var_45 == "s"


def test_13():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={" was already marked done": "successors"}
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.static_order()
    var_47 = var_0.static_order()
    var_48 = next(var_47)
    assert var_48 == "s"
    var_49 = var_0.is_active()
    assert var_49 is True
