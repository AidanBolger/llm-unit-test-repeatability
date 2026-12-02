#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    subject_graphlib_.TopologicalSorter(graph={})


def test_1():
    var_9 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_9, subject_graphlib_.TopologicalSorter)


def test_2():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_5.get_ready()


@pytest.mark.xfail(strict=True)
def test_3():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.__bool__()


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.done()


def test_5():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.add(-1)


def test_6():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.prepare()


def test_7():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.prepare()
    var_29 = var_15.is_active()
    assert var_29 is False


@pytest.mark.xfail(strict=True)
def test_8():
    var_29 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_30 = var_29.static_order()
    next(var_30)


def test_9():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.add(-1)
    var_0.prepare()
    var_0.done()
    var_17 = var_0.__bool__()
    assert var_17 is True


def test_10():
    var_12 = subject_graphlib_._NodeInfo(node="V-&DKr}vyC?@")
    assert isinstance(var_12, subject_graphlib_._NodeInfo)
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.prepare()
    var_18 = float
    with pytest.raises(ValueError):
        var_15.add(var_18)


def test_11():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_23 = var_0.static_order()
    var_0.done(*var_23)
    with pytest.raises(ValueError):
        var_0.prepare()


def test_12():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.add(-1)
    var_0.prepare()


def test_13():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done()


def test_14():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.add(-1)
    var_34 = var_15.static_order()
    var_35 = next(var_34)
    assert var_35 == -1


def test_15():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.add(-1)
    var_15.prepare()
    subject_graphlib_.CycleError()
    var_15.get_ready()
    var_33 = var_15.is_active()
    assert var_33 is True


def test_16():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.add(-1)
    var_21 = var_0.static_order()
    with pytest.raises(ValueError):
        var_0.done(*var_21)


def test_17():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.add(node=complex(404.1179, 3448.2369453))
    var_15.static_order()
    var_15.add(-1)
    var_15.static_order()
    var_15.add(-1)


def test_18():
    var_31 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_31, subject_graphlib_.TopologicalSorter)
    var_31.add(node=False)
    var_31.prepare()
    with pytest.raises(ValueError):
        var_31.done(*b"\x92x\x85\xc3\x03\xa3\x81\x10\xcaX\xc3l\x16b")


@pytest.mark.xfail(strict=True)
def test_19():
    subject_graphlib_.TopologicalSorter(
        graph={
            "Nodes cannot be added after a call to prepare()": "^Y/4-lMr\x0c2U\t~Lt",
            "successors": True,
        }
    )
