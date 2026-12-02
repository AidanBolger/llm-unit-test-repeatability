#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_19 = subject_graphlib_.TopologicalSorter(graph={})
    var_19.prepare()


def test_1():
    subject_graphlib_.CycleError()
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)


def test_2():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    with pytest.raises(ValueError):
        var_0.add(node=str)


def test_3():
    var_19 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_19, subject_graphlib_.TopologicalSorter)
    var_19.prepare()
    var_41 = var_19.__bool__()
    assert var_41 is False


@pytest.mark.xfail(strict=True)
def test_4():
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)
    var_28 = var_26.static_order()
    next(var_28)


def test_5():
    var_7 = subject_graphlib_._NodeInfo(node=bool)
    assert isinstance(var_7, subject_graphlib_._NodeInfo)
    var_10 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_10, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_10.get_ready()


@pytest.mark.xfail(strict=True)
def test_6():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.__bool__()


def test_7():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    subject_graphlib_.TopologicalSorter()
    with pytest.raises(ValueError):
        var_0.done()


def test_8():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.prepare()
    var_5.done()


def test_9():
    subject_graphlib_.CycleError()
    var_28 = subject_graphlib_._NodeInfo(
        node=b"\x86$\x8f\x08\xef\xaf\xc1\r~\xc3\x85\xd0+u\xd1\xef\xcd\x0c"
    )
    assert isinstance(var_28, subject_graphlib_._NodeInfo)


def test_10():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.prepare()
    var_32 = var_5.__bool__()
    assert var_32 is False


def test_11():
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)
    var_26.add(node=var_26)


def test_12():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.add(node=var_5)
    var_5.prepare()
    with pytest.raises(ValueError):
        var_5.prepare()


def test_13():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.prepare()
    var_5.get_ready()


def test_14():
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)
    var_26.add(node=var_26)
    var_26.prepare()


def test_15():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.add(node=(-1719.89, "[_\n|G;/\x0c*8\x0b %;B"))
    var_54 = var_5.static_order()
    next(var_54)


@pytest.mark.xfail(strict=True)
def test_16():
    var_25 = subject_graphlib_._NodeInfo(node=225.87)
    assert isinstance(var_25, subject_graphlib_._NodeInfo)
    subject_graphlib_.CycleError()
    var_29 = dict
    subject_graphlib_.TopologicalSorter(
        graph={
            "prepare() must be called first": var_29,
            " was not added using add()": var_25,
            'Add a new node and its predecessors to the graph.\n\n        Both the *node* and all elements in *predecessors* must be hashable.\n\n        If called multiple times with the same node argument, the set of dependencies\n        will be the union of all dependencies passed in.\n\n        It is possible to add a node with no dependencies (*predecessors* is not provided)\n        as well as provide a dependency twice. If a node that has not been provided before\n        is included among *predecessors* it will be automatically added to the graph with\n        no predecessors of its own.\n\n        Raises ValueError if called after "prepare".\n        ': True,
        }
    )


@pytest.mark.xfail(strict=True)
def test_17():
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)
    var_26.add(node=var_26)
    var_64 = var_26.static_order()
    var_65 = next(var_64)
    assert isinstance(var_65, subject_graphlib_.TopologicalSorter)
    next(var_64)


@pytest.mark.xfail(strict=True)
def test_18():
    var_45 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_45, subject_graphlib_.TopologicalSorter)
    var_45.add(
        node=lambda *args, **kwargs: 'Returns an iterable of nodes in a topological order.\n\n        The particular order that is returned may depend on the specific\n        order in which the items were inserted in the graph.\n\n        Using this method does not require to call "prepare" or "done". If any\n        cycle is detected, :exc:`CycleError` will be raised.\n        '
    )
    var_47 = var_45.static_order()
    next(var_47)
    var_45.is_active()
    var_54 = var_45.__bool__()
    assert var_54 is True
    var_45.add(
        [
            -423.48,
            'Returns an iterable of nodes in a topological order.\n\n        The particular order that is returned may depend on the specific\n        order in which the items were inserted in the graph.\n\n        Using this method does not require to call "prepare" or "done". If any\n        cycle is detected, :exc:`CycleError` will be raised.\n        ',
        ],
        *var_54
    )


def test_19():
    var_26 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_26, subject_graphlib_.TopologicalSorter)
    var_26.add(node=var_26)
    var_26.add(node=var_26)
    with pytest.raises(ValueError):
        var_26.is_active()


def test_20():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_5.add(286.97, *b"hu7\xab\x1b\xe8")
