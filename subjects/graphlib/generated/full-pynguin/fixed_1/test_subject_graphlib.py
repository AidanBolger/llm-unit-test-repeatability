#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.add(node=var_0)


def test_1():
    var_6 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_6, subject_graphlib_.TopologicalSorter)
    var_6.prepare()


def test_2():
    var_13 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_13, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_13.get_ready()


def test_3():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_107 = var_0.is_active()
    assert var_107 is False


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    with pytest.raises(ValueError):
        var_0.done()


def test_5():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done()


@pytest.mark.xfail(strict=True)
def test_6():
    var_13 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_13, subject_graphlib_.TopologicalSorter)
    var_28 = var_13.static_order()
    next(var_28)


def test_7():
    subject_graphlib_.CycleError()


@pytest.mark.xfail(strict=True)
def test_8():
    subject_graphlib_.CycleError()
    var_38 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_38, subject_graphlib_.TopologicalSorter)
    var_38.__bool__()


def test_9():
    var_6 = subject_graphlib_._NodeInfo(node=4001.03)
    assert isinstance(var_6, subject_graphlib_._NodeInfo)


def test_10():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)


def test_11():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_1 = var_0.static_order()
    var_0.done(*var_1)
    with pytest.raises(ValueError):
        var_0.add(node=var_0)


def test_12():
    var_38 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_38, subject_graphlib_.TopologicalSorter)
    var_38.add(node=var_38)
    var_38.prepare()
    var_51 = var_38.is_active()
    assert var_51 is True
    with pytest.raises(ValueError):
        var_38.prepare()


def test_13():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    var_0.prepare()
    var_0.get_ready()


def test_14():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    var_0.prepare()


@pytest.mark.xfail(strict=True)
def test_15():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    var_28 = var_0.static_order()
    var_29 = next(var_28)
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    next(var_28)


@pytest.mark.xfail(strict=True)
def test_16():
    subject_graphlib_.TopologicalSorter(
        graph={
            ": unknown status ": " was already marked done: was not added using add()",
            " was already marked done": "cannot prepare() more than once-nodes are in a cycle",
            'Return ``True`` if more progress can be made and ``False`` otherwise.\n\n        Progress can be made if cycles do not block the resolution and either there\n        are still nodes ready that haven\'t yet been returned by "get_ready" or the\n        number of nodes marked "done" is less than the number that have been returned\n        by "get_ready".\n\n        Raises ValueError if called without calling "prepare" previously.\n        ': -829,
        }
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    var_31 = var_0.static_order()
    var_32 = next(var_31)
    assert isinstance(var_32, subject_graphlib_.TopologicalSorter)
    var_34 = var_0.is_active()
    assert var_34 is True
    next(var_31)
