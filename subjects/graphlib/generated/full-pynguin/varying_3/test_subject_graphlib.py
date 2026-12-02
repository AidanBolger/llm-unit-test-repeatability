#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={
            "Subclass of ValueError raised by TopologicalSorter.prepare if cycles\n    exist in the working graph.\n\n    If multiple cycles exist, only one undefined choice among them will be reported\n    and included in the exception. The detected cycle can be accessed via the second\n    element in the *args* attribute of the exception instance and consists in a list\n    of nodes, such that each node is, in the graph, an immediate predecessor of the\n    next node in the list. In the reported list, the first and the last node will be\n    the same, to make it clear that it is cyclic.\n    ": 'dBM\x0bE`q"\tF*'
        }
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()


def test_1():
    var_48 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_48, subject_graphlib_.TopologicalSorter)


def test_2():
    var_70 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_70, subject_graphlib_.TopologicalSorter)
    var_70.prepare()


@pytest.mark.xfail(strict=True)
def test_3():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.__bool__()


def test_4():
    var_19 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_19, subject_graphlib_.TopologicalSorter)
    var_19.prepare()
    var_22 = var_19.__bool__()
    assert var_22 is False


def test_5():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.done()


def test_6():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_1 = var_0.static_order()
    var_2 = subject_graphlib_.CycleError(*var_1)
    assert isinstance(var_2, subject_graphlib_.CycleError)


def test_7():
    var_22 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_22, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_22.get_ready()


def test_8():
    var_19 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_19, subject_graphlib_.TopologicalSorter)
    var_19.prepare()
    var_19.get_ready()


def test_9():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.done(*[])
    subject_graphlib_.CycleError()
    var_4 = var_0.get_ready()
    with pytest.raises(ValueError):
        var_0.add(-272, *var_4)


@pytest.mark.xfail(strict=True)
def test_10():
    subject_graphlib_.TopologicalSorter(
        graph={
            'Returns an iterable of nodes in a topological order.\n\n        The particular order that is returned may depend on the specific\n        order in which the items were inserted in the graph.\n\n        Using this method does not require to call "prepare" or "done". If any\n        cycle is detected, :exc:`CycleError` will be raised.\n        ': 'Return ``True`` if more progress can be made and ``False`` otherwise.\n\n        Progress can be made if cycles do not block the resolution and either there\n        are still nodes ready that haven\'t yet been returned by "get_ready" or the\n        number of nodes marked "done" is less than the number that have been returned\n        by "get_ready".\n\n        Raises ValueError if called without calling "prepare" previously.\n        ',
            " was not added using add()": 2058,
            "Nodes cannot be added after a call to prepare()": True,
        }
    )


def test_11():
    var_15 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_15, subject_graphlib_.TopologicalSorter)
    var_15.prepare()
    var_15.done()


@pytest.mark.xfail(strict=True)
def test_12():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={
            "Subclass of ValueError raised by TopologicalSorter.prepare if cycles\n    exist in the working graph.\n\n    If multiple cycles exist, only one undefined choice among them will be reported\n    and included in the exception. The detected cycle can be accessed via the second\n    element in the *args* attribute of the exception instance and consists in a list\n    of nodes, such that each node is, in the graph, an immediate predecessor of the\n    next node in the list. In the reported list, the first and the last node will be\n    the same, to make it clear that it is cyclic.\n    ": 'dBM\x0bE`q"\tF*'
        }
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_7 = var_0.static_order()
    var_8 = next(var_7)
    assert var_8 == "d"
    var_0.done()
    var_10 = var_0.static_order()
    next(var_10)


def test_13():
    var_0 = subject_graphlib_.TopologicalSorter(
        graph={
            "Subclass of ValueError raised by TopologicalSorter.prepare if cycles\n    exist in the working graph.\n\n    If multiple cycles exist, only one undefined choice among them will be reported\n    and included in the exception. The detected cycle can be accessed via the second\n    element in the *args* attribute of the exception instance and consists in a list\n    of nodes, such that each node is, in the graph, an immediate predecessor of the\n    next node in the list. In the reported list, the first and the last node will be\n    the same, to make it clear that it is cyclic.\n    ": 'dBM\x0bE`q"\tF*'
        }
    )
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_7 = var_0.static_order()
    var_8 = next(var_7)
    assert var_8 == "d"


@pytest.mark.xfail(strict=True)
def test_14():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(var_0)
    var_0.prepare()
    var_0.done()
    var_4 = var_0.is_active()
    assert var_4 is True
    var_0.get_ready()
    subject_graphlib_.CycleError()
    var_0.is_active()
    subject_graphlib_.CycleError()
    var_9 = var_0.__bool__()
    assert var_9 is True
    var_0.done(*var_9)
