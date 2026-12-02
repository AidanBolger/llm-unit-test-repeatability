#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    var_0 = subject_graphlib_.TopologicalSorter(graph={})
    var_0.prepare()


def test_1():
    var_4 = subject_graphlib_._NodeInfo(node=False)
    assert isinstance(var_4, subject_graphlib_._NodeInfo)
    var_7 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_7, subject_graphlib_.TopologicalSorter)


def test_2():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_43 = var_0.static_order()
    with pytest.raises(ValueError):
        var_0.add({}, *var_43)


def test_3():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_20.prepare()


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=var_0)
    var_0.add(var_0)
    with pytest.raises(ValueError):
        var_0.get_ready()


def test_5():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_2 = var_0.is_active()
    assert var_2 is False


def test_6():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.done()


@pytest.mark.xfail(strict=True)
def test_7():
    var_32 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_32, subject_graphlib_.TopologicalSorter)
    var_33 = var_32.static_order()
    next(var_33)


def test_8():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    with pytest.raises(ValueError):
        var_0.prepare()


@pytest.mark.xfail(strict=True)
def test_9():
    var_5 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_5, subject_graphlib_.TopologicalSorter)
    var_21 = lambda *args, **kwargs: "guV"
    var_5.add(var_21)
    var_5.__bool__()


def test_10():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=set)
    var_0.static_order()
    var_0.prepare()
    var_35 = var_0.__bool__()
    assert var_35 is True


def test_11():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(var_0)


def test_12():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_20.prepare()
    var_20.done()


def test_13():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    var_0.get_ready()


def test_14():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=complex(-1066.8, 1233.56537))
    var_0.prepare()


def test_15():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=set)
    var_32 = var_0.static_order()
    next(var_32)


@pytest.mark.xfail(strict=True)
def test_16():
    subject_graphlib_.TopologicalSorter(
        graph={
            'Mark the graph as finished and check for cycles in the graph.\n\n        If any cycle is detected, "CycleError" will be raised, but "get_ready" can\n        still be used to obtain as many nodes as possible until cycles block more\n        progress. After a call to this function, the graph cannot be modified and\n        therefore no more nodes can be added using "add".\n        ': True,
            'Return ``True`` if more progress can be made and ``False`` otherwise.\n\n        Progress can be made if cycles do not block the resolution and either there\n        are still nodes ready that haven\'t yet been returned by "get_ready" or the\n        number of nodes marked "done" is less than the number that have been returned\n        by "get_ready".\n\n        Raises ValueError if called without calling "prepare" previously.\n        ': 'P\\"&?',
        }
    )


def test_17():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=complex(-1066.8, 1233.56537))
    var_44 = var_0.static_order()
    with pytest.raises(ValueError):
        var_0.add({}, *var_44)


def test_18():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=complex(-4533.2834, -332.4))
    var_38 = var_0.static_order()
    var_0.add(node=-4400)
    var_40 = next(var_38)
    assert var_40 == (-4533.2834 - 332.4j)
    subject_graphlib_.TopologicalSorter()
    var_42 = var_0.is_active()
    assert var_42 is True
    subject_graphlib_.TopologicalSorter()


def test_19():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(node=None)
    var_53 = var_0.static_order()
    with pytest.raises(ValueError):
        var_0.done(*var_53)


def test_20():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(None, *"nf\\O\x0cS>KFhA+.~")
    var_0.prepare()


def test_21():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.add(None, *"nf\\O\x0cS>KFhA+.~")
    var_58 = var_0.static_order()
    with pytest.raises(ValueError):
        var_0.add({}, *var_58)


def test_22():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    with pytest.raises(ValueError):
        var_0.done(*[-1070.08])
