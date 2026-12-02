#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    subject_graphlib_.CycleError()
    var_18 = subject_graphlib_.TopologicalSorter(graph={})
    var_18.add(complex(-1662.0, 45.0))
    var_23 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_23, subject_graphlib_.TopologicalSorter)


def test_1():
    var_16 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_16, subject_graphlib_.TopologicalSorter)
    var_16.add(node=bool)


def test_2():
    var_35 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_35, subject_graphlib_.TopologicalSorter)
    var_35.prepare()


@pytest.mark.xfail(strict=True)
def test_3():
    var_1 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_1, subject_graphlib_.TopologicalSorter)
    var_1.__bool__()


def test_4():
    var_16 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_16, subject_graphlib_.TopologicalSorter)
    var_16.add(node=var_16)
    var_49 = var_16.static_order()
    var_50 = next(var_49)
    assert isinstance(var_50, subject_graphlib_.TopologicalSorter)


@pytest.mark.xfail(strict=True)
def test_5():
    var_28 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_28, subject_graphlib_.TopologicalSorter)
    var_41 = var_28.static_order()
    next(var_41)


def test_6():
    var_0 = subject_graphlib_._NodeInfo(node=132)
    assert isinstance(var_0, subject_graphlib_._NodeInfo)


def test_7():
    var_0 = subject_graphlib_._NodeInfo(node=(False, ".#'x~\t9", 0))
    assert isinstance(var_0, subject_graphlib_._NodeInfo)
    var_1 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_1, subject_graphlib_.TopologicalSorter)
    var_1.prepare()
    var_1.static_order()
    var_25 = var_1.__bool__()
    assert var_25 is False
    var_1.get_ready()
    subject_graphlib_.CycleError()
    var_28 = var_1.static_order()
    with pytest.raises(ValueError):
        var_1.add(var_25, *var_28)


def test_8():
    subject_graphlib_.CycleError()
    var_18 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_18, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_18.done()


def test_9():
    var_0 = subject_graphlib_._NodeInfo(node=5282)
    assert isinstance(var_0, subject_graphlib_._NodeInfo)
    var_1 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_1, subject_graphlib_.TopologicalSorter)
    var_25 = subject_graphlib_.TopologicalSorter()
    var_25.add(complex(-1662.0, 45.0))
    with pytest.raises(ValueError):
        var_1.get_ready()


@pytest.mark.xfail(strict=True)
def test_10():
    var_16 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_16, subject_graphlib_.TopologicalSorter)
    var_16.add(node=var_16)
    var_23 = var_16.static_order()
    var_30 = next(var_23)
    assert isinstance(var_30, subject_graphlib_.TopologicalSorter)
    next(var_23)


def test_11():
    var_35 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_35, subject_graphlib_.TopologicalSorter)
    subject_graphlib_.CycleError()
    var_35.prepare()
    var_35.get_ready()


def test_12():
    var_28 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_28, subject_graphlib_.TopologicalSorter)
    var_28.prepare()
    var_28.static_order()
    var_42 = var_28.__bool__()
    assert var_42 is False
    var_28.get_ready()
    var_28.done()
    subject_graphlib_.TopologicalSorter()
    with pytest.raises(ValueError):
        var_28.add(complex(-1662.0, 45.0))


def test_13():
    var_16 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_16, subject_graphlib_.TopologicalSorter)
    var_16.add(node=bool)
    var_16.prepare()


@pytest.mark.xfail(strict=True)
def test_14():
    subject_graphlib_.TopologicalSorter(
        graph={
            'Returns an iterable of nodes in a topological order.\n\n        The particular order that is returned may depend on the specific\n        order in which the items were inserted in the graph.\n\n        Using this method does not require to call "prepare" or "done". If any\n        cycle is detected, :exc:`CycleError` will be raised.\n        ': "npredecessors",
            'Marks a set of nodes returned by "get_ready" as processed.\n\n        This method unblocks any successor of each node in *nodes* for being returned\n        in the future by a call to "get_ready".\n\n        Raises ValueError if any node in *nodes* has already been marked as\n        processed by a previous call to this method, if a node was not added to the\n        graph by using "add" or if called without calling "prepare" previously or if\n        node has not yet been returned by "get_ready".\n        ': -2277,
        }
    )


def test_15():
    subject_graphlib_.CycleError()
    var_18 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_18, subject_graphlib_.TopologicalSorter)
    var_18.add(complex(-1662.0, 45.0))
    var_20 = var_18.static_order()
    var_21 = next(var_20)
    assert var_21 == (-1662 + 45j)
    var_22 = var_18.is_active()
    assert var_22 is True
    with pytest.raises(ValueError):
        var_18.prepare()


def test_16():
    var_16 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_16, subject_graphlib_.TopologicalSorter)
    var_16.add(node=var_16)
    var_16.add(node=var_16)
    subject_graphlib_.CycleError()
