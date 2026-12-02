import pytest
import subject_graphlib as subject


def test_fault_01():
    with pytest.raises(subject.CycleError):
        subject.TopologicalSorter({'a': {'a'}}).prepare()


def test_fault_02():
    graph = subject.TopologicalSorter({'b': ['a']})
    graph.prepare()
    assert graph.get_ready() == ('a',)
    graph.done('a')
    assert graph.get_ready() == ('b',)


def test_fault_03():
    graph = subject.TopologicalSorter({'a': [], 'b': []})
    graph.prepare()
    assert set(graph.get_ready()) == {'a', 'b'}
