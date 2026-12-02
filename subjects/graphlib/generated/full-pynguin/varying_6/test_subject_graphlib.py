#  This file was automatically generated using Pynguin.

import pytest
import sys
import subject_graphlib

subject_graphlib_ = sys.modules["subject_graphlib"]


def test_0():
    subject_graphlib_.TopologicalSorter(graph={})


def test_1():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)


def test_2():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    with pytest.raises(ValueError):
        var_0.get_ready()


@pytest.mark.xfail(strict=True)
def test_3():
    var_29 = subject_graphlib_.TopologicalSorter(
        graph={
            "cannot prepare() more than once": "CycleErrorprepare() must be called first"
        }
    )
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_29.__bool__()


def test_4():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_1 = lambda *args, **kwargs: -1215
    var_0.add(var_1)
    with pytest.raises(ValueError):
        var_0.done()


def test_5():
    var_29 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_29.add(node=var_29)


def test_6():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()
    with pytest.raises(ValueError):
        var_0.prepare()


def test_7():
    var_0 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_0, subject_graphlib_.TopologicalSorter)
    var_0.prepare()


def test_8():
    var_29 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_29.prepare()
    var_35 = var_29.__bool__()
    assert var_35 is False


def test_9():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_20.prepare()
    var_29 = var_20.is_active()
    assert var_29 is False


@pytest.mark.xfail(strict=True)
def test_10():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_21 = var_20.static_order()
    next(var_21)


def test_11():
    var_2 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_2, subject_graphlib_.TopologicalSorter)
    var_2.prepare()
    var_2.get_ready()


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
    with pytest.raises(ValueError):
        var_0.add(True)


def test_14():
    var_29 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_29.add(node=var_29)
    var_29.prepare()


def test_15():
    var_29 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_29, subject_graphlib_.TopologicalSorter)
    var_29.add(node=var_29)
    var_29.prepare()
    var_29.get_ready()


def test_16():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_20.add(node=var_20)
    var_20.add(node=var_20)
    var_31 = var_20.static_order()
    var_32 = next(var_31)
    assert isinstance(var_32, subject_graphlib_.TopologicalSorter)


@pytest.mark.xfail(strict=True)
def test_17():
    var_20 = subject_graphlib_.TopologicalSorter(graph={})
    var_20.add(node=var_20)
    var_34 = var_20.static_order()
    var_35 = next(var_34)
    assert isinstance(var_35, subject_graphlib_.TopologicalSorter)
    next(var_34)


@pytest.mark.xfail(strict=True)
def test_18():
    var_20 = subject_graphlib_.TopologicalSorter()
    assert isinstance(var_20, subject_graphlib_.TopologicalSorter)
    var_20.add(node=var_20)
    var_34 = var_20.static_order()
    var_38 = next(var_34)
    assert isinstance(var_38, subject_graphlib_.TopologicalSorter)
    var_20.get_ready()
    var_41 = var_20.__bool__()
    assert var_41 is True
    next(var_34)
