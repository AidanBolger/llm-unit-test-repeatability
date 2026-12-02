#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


@pytest.mark.xfail(strict=True)
def test_0():
    var_18 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_18, subject_graphlib_.TopologicalSorter)
    subject_graphlib_.TopologicalSorter(graph=var_18)


def test_1():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.add(var_36)


def test_2():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_2 = var_0.__bool__()
    assert var_2 is False
    with pytest.raises(ValueError):
        var_0.add(var_2)


def test_3():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.get_ready()


def test_5():
    var_18 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_18, subject_graphlib_.TopologicalSorter)
    var_18.add(var_18)
    var_33 = var_18.static_order()
    var_34 = next(var_33)
    assert isinstance(var_34, subject_graphlib_.TopologicalSorter)
    var_32 = var_18.is_active()
    assert var_32 is True


def test_6():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_2 = var_0.__bool__()
    assert var_2 is False


def test_7():
    var_28 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_28, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_28.done()


def test_8():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(var_0)
    var_0.prepare()


@pytest.mark.xfail(strict=True)
def test_9():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_76 = var_36.static_order()
    next(var_76)


def test_10():
    var_30 = {}
    var_34 = subject_graphlib_.TopologicalSorter(graph=var_30)
    with pytest.raises(ValueError):
        var_34.is_active()


def test_11():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_2 = var_0.__bool__()
    assert var_2 is False
    var_0.done()


def test_12():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.add(var_36)
    var_60 = var_36.static_order()
    var_62 = next(var_60)
    assert isinstance(var_62, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_36.prepare()


def test_13():
    var_18 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_18, subject_graphlib_.TopologicalSorter)
    var_18.add(var_18)
    var_18.add(var_18)


@pytest.mark.xfail(strict=True)
def test_14():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.add(var_36)
    var_52 = var_36.static_order()
    var_54 = next(var_52)
    assert isinstance(var_54, subject_graphlib_.TopologicalSorter)
    next(var_52)


@pytest.mark.xfail(strict=True)
def test_15():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.add(var_36)
    var_60 = var_36.static_order()
    var_62 = next(var_60)
    assert isinstance(var_62, subject_graphlib_.TopologicalSorter)
    subject_graphlib_.TopologicalSorter(
        graph={
            "nodes are in a cycle": 'CycleError,Returns an iterable of nodes in a topological order.\n\n        The particular order that is returned may depend on the specific\n        order in which the items were inserted in the graph.\n\n        Using this method does not require to call "prepare" or "done". If any\n        cycle is detected, :exc:`CycleError` will be raised.\n        ,npredecessors,Nodes cannot be added after a call to prepare()',
            "successors": -4959.76,
        }
    )


def test_16():
    var_36 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_36, subject_graphlib_.TopologicalSorter)
    var_36.add(var_36)
    var_67 = var_36.static_order()
    var_69 = next(var_67)
    assert isinstance(var_69, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_36.done(*(2411,))
