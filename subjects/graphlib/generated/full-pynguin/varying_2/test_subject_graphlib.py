#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


@pytest.mark.xfail(strict=True)
def test_0():
    subject_graphlib_.TopologicalSorter(
        graph={
            'Add a new node and its predecessors to the graph.\n\n        Both the *node* and all elements in *predecessors* must be hashable.\n\n        If called multiple times with the same node argument, the set of dependencies\n        will be the union of all dependencies passed in.\n\n        It is possible to add a node with no dependencies (*predecessors* is not provided)\n        as well as provide a dependency twice. If a node that has not been provided before\n        is included among *predecessors* it will be automatically added to the graph with\n        no predecessors of its own.\n\n        Raises ValueError if called after "prepare".\n        ': '{`<Tg+BL{"[}v%d',
            "node ": '_k*mg2,(7ww"|":V2@',
            "Subclass of ValueError raised by TopologicalSorter.prepare if cycles\n    exist in the working graph.\n\n    If multiple cycles exist, only one undefined choice among them will be reported\n    and included in the exception. The detected cycle can be accessed via the second\n    element in the *args* attribute of the exception instance and consists in a list\n    of nodes, such that each node is, in the graph, an immediate predecessor of the\n    next node in the list. In the reported list, the first and the last node will be\n    the same, to make it clear that it is cyclic.\n    ": -1152.72,
        }
    )


def test_1():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.prepare()


def test_2():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=2070)


def test_3():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=lambda *args, **kwargs: [-2811.88])
    var_125 = var_21.static_order()
    next(var_125)
    with pytest.raises(ValueError):
        var_21.prepare()


def test_4():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=-1)
    with pytest.raises(ValueError):
        var_21.get_ready()


def test_5():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.prepare()
    var_10.get_ready()


def test_6():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.prepare()
    var_14 = subject_graphlib_.TopologicalSorter()
    var_23 = var_10.__bool__()
    assert var_23 is False
    with pytest.raises(ValueError):
        var_14.is_active()


def test_7():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.prepare()
    var_23 = var_10.__bool__()
    assert var_23 is False


def test_8():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.done()


def test_9():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=2070)
    var_21.prepare()


def test_10():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=2070)
    var_108 = var_21.static_order()
    var_109 = next(var_108)
    assert var_109 == 2070


@pytest.mark.xfail(strict=True)
def test_11():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.__bool__()


def test_12():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.add(node=var_10)
    var_10.prepare()
    var_10.get_ready()


@pytest.mark.xfail(strict=True)
def test_13():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_2 = var_0.static_order()
    next(var_2)


@pytest.mark.xfail(strict=True)
def test_14():
    var_21 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_21, subject_graphlib_.TopologicalSorter)
    var_21.add(node=lambda *args, **kwargs: [-2811.88])
    var_125 = var_21.static_order()
    next(var_125)
    next(var_125)


def test_15():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.add(node=var_10)
    var_36 = var_10.static_order()
    var_37 = next(var_36)
    assert isinstance(var_37, subject_graphlib_.TopologicalSorter)
    var_10.get_ready()
    var_10.done()
    var_45 = var_10.__bool__()
    assert var_45 is True


def test_16():
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    var_10.add(node=var_10)
    var_36 = var_10.static_order()
    var_37 = next(var_36)
    assert isinstance(var_37, subject_graphlib_.TopologicalSorter)
    var_10.done()
    with pytest.raises(ValueError):
        var_10.add("Zcpr 4&bA\x0b\tVp*")
