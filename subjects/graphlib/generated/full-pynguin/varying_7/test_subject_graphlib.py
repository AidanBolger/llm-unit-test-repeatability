#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)


def test_1():
    var_49 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_49, subject_graphlib_.TopologicalSorter)


def test_2():
    var_49 = subject_graphlib_.TopologicalSorter(graph={})
    var_49.add(node=var_49)
    var_49.prepare()
    with pytest.raises(ValueError):
        var_49.add([])


def test_3():
    var_59 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_59.prepare()


def test_4():
    var_49 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_49, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_49.get_ready()


def test_5():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    with pytest.raises(ValueError):
        var_0.is_active()


def test_6():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_61 = var_59.static_order()
    var_62 = next(var_61)
    assert var_62 == "Z"


def test_7():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_59.done()


def test_8():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_59.prepare()
    var_59.done()


def test_9():
    var_59 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_95 = var_59.static_order()
    var_59.done(*var_95)
    with pytest.raises(ValueError):
        var_59.prepare()


def test_10():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_59.prepare()
    var_65 = var_59.__bool__()
    assert var_65 is True


def test_11():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_59.prepare()


def test_12():
    var_49 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_49, subject_graphlib_.TopologicalSorter)
    var_49.prepare()
    var_49.get_ready()


def test_13():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_59.prepare()
    var_89 = var_59.get_ready()
    var_59.done(*var_89)


def test_14():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_86 = var_59.static_order()
    with pytest.raises(ValueError):
        var_59.done(*var_86)


def test_15():
    var_59 = subject_graphlib_.TopologicalSorter(
        graph={"CycleError": 1517.28, "CycleError": "Z&vF'"}
    )
    assert isinstance(var_59, subject_graphlib_.TopologicalSorter)
    var_61 = var_59.static_order()
    var_62 = next(var_61)
    assert var_62 == "Z"
    var_63 = var_59.__bool__()
    assert var_63 is True


def test_16():
    var_89 = subject_graphlib_.TopologicalSorter(
        graph={
            " was not added using add()": 'Return ``True`` if more progress can be made and ``False`` otherwise.\n\n        Progress can be made if cycles do not block the resolution and either there\n        are still nodes ready that haven\'t yet been returned by "get_ready" or the\n        number of nodes marked "done" is less than the number that have been returned\n        by "get_ready".\n\n        Raises ValueError if called without calling "prepare" previously.\n         Return a tuple of all the nodes that are ready.\n\n        Initially it returns all nodes with no predecessors; once those are marked\n        as processed by calling "done", further calls will return all new nodes that\n        have all their predecessors already processed. Once no more progress can be made,\n        empty tuples are returned.\n\n        Raises ValueError if called without calling "prepare" previously.\n         CycleError successors'
        }
    )
    assert isinstance(var_89, subject_graphlib_.TopologicalSorter)
    var_89.prepare()
