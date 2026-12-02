import pytest

import subject_graphlib


def test_module_exports():
    assert subject_graphlib.__all__ == ["TopologicalSorter", "CycleError"]
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_none_graph():
    sorter = subject_graphlib.TopologicalSorter(None)
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.is_active() is True

    sorter.done("A")

    assert sorter.is_active() is False
    assert sorter.get_ready() == ()


def test_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")
    sorter.add("C")
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "C")


def test_linear_dependency_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
        "C": ["B"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.get_ready() == ()

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_multiple_predecessors():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": ["A", "B"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert not sorter.is_active()


def test_predecessors_automatically_added():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert not sorter.is_active()


def test_adding_same_node_unions_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("C", "A")
    sorter.add("C", "B")
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert not sorter.is_active()


def test_duplicate_predecessor_is_counted_correctly():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A", "A")
    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert not sorter.is_active()


def test_graph_constructor_preserves_insertion_order():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": [],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "C")


def test_done_multiple_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": ["A", "B"],
        "D": ["A"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A", "B")

    assert sorter.get_ready() == ("C", "D")

    sorter.done("C", "D")
    assert not sorter.is_active()


def test_ready_nodes_are_returned_only_once():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.get_ready() == ()
    assert sorter.get_ready() == ()


def test_is_active_tracks_unprocessed_ready_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")
    sorter.prepare()

    assert sorter.is_active() is True

    assert sorter.get_ready() == ("A", "B")
    assert sorter.is_active() is True

    sorter.done("A")
    assert sorter.is_active() is True

    sorter.done("B")
    assert sorter.is_active() is False


def test_bool_matches_is_active():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert bool(sorter) is True

    sorter.get_ready()
    assert bool(sorter) is True

    sorter.done("A")
    assert bool(sorter) is False


def test_done_unblocks_multiple_successors():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
        "C": ["A"],
        "D": ["A"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ("B", "C", "D")


def test_shared_predecessor_does_not_release_node_too_early():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": ["A", "B"],
        "D": ["C"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert sorter.get_ready() == ("D",)


def test_prepare_must_be_called_before_get_ready():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare"):
        sorter.get_ready()


def test_prepare_must_be_called_before_is_active():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare"):
        sorter.is_active()


def test_prepare_must_be_called_before_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    with pytest.raises(ValueError, match="prepare"):
        sorter.done("A")


def test_prepare_can_only_be_called_once():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare"):
        sorter.prepare()


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot be added"):
        sorter.add("A")


def test_add_after_prepare_raises_even_for_existing_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot be added"):
        sorter.add("A")


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="was not added"):
        sorter.done("unknown")


def test_done_node_that_is_not_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
    })
    sorter.prepare()

    with pytest.raises(ValueError, match="was not passed out"):
        sorter.done("B")


def test_done_node_already_marked_done_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()
    sorter.get_ready()
    sorter.done("A")

    with pytest.raises(ValueError, match="already marked done"):
        sorter.done("A")


def test_done_node_before_get_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    with pytest.raises(ValueError, match="was not passed out"):
        sorter.done("A")


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("A", [])


def test_unhashable_node_in_constructor_raises_type_error():
    with pytest.raises(TypeError):
        subject_graphlib.TopologicalSorter({[]: []})


def test_static_order_simple_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
        "C": ["B"],
    })

    assert list(sorter.static_order()) == ["A", "B", "C"]


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": [],
    })

    assert list(sorter.static_order()) == ["A", "B", "C"]


def test_static_order_multiple_dependencies():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": [],
        "C": ["A", "B"],
        "D": ["A"],
        "E": ["C", "D"],
    })

    result = list(sorter.static_order())

    assert len(result) == 5
    assert set(result) == {"A", "B", "C", "D", "E"}

    positions = {node: result.index(node) for node in result}

    assert positions["A"] < positions["C"]
    assert positions["B"] < positions["C"]
    assert positions["A"] < positions["D"]
    assert positions["C"] < positions["E"]
    assert positions["D"] < positions["E"]


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_returns_generator():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    result = sorter.static_order()

    assert iter(result) is result
    assert next(result) == "A"

    with pytest.raises(StopIteration):
        next(result)


def test_static_order_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "A": ["C"],
        "B": ["A"],
        "C": ["B"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        list(sorter.static_order())

    assert "nodes are in a cycle" in exc_info.value.args[0]
    assert len(exc_info.value.args[1]) >= 2


def test_cycle_error_contains_closed_cycle():
    graph = {
        "A": ["C"],
        "B": ["A"],
        "C": ["B"],
    }
    sorter = subject_graphlib.TopologicalSorter(graph)

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]

    for current, successor in zip(cycle, cycle[1:]):
        assert current in graph[successor]


def test_cycle_error_is_value_error_subclass():
    sorter = subject_graphlib.TopologicalSorter({
        "A": ["B"],
        "B": ["A"],
    })

    with pytest.raises(ValueError):
        sorter.prepare()


def test_cycle_with_independent_node_allows_partial_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["C"],
        "C": ["B"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_with_resolvable_nodes_allows_partial_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
        "C": ["B", "D"],
        "D": ["C"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert sorter.get_ready() == ()

    assert sorter.is_active() is False


def test_cycle_error_only_reported_during_prepare():
    sorter = subject_graphlib.TopologicalSorter({
        "A": ["B"],
        "B": ["A"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare"):
        sorter.prepare()


def test_self_loop_is_detected_as_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "A": ["A"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle == ["A", "A"]


def test_disconnected_components_are_processed():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
        "C": [],
        "D": ["C"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "C")

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("C")
    assert sorter.get_ready() == ("D",)

    sorter.done("B", "D")
    assert not sorter.is_active()


def test_nodes_with_none_as_value():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(None)
    sorter.add("A", None)
    sorter.prepare()

    assert sorter.get_ready() == (None,)

    sorter.done(None)
    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert not sorter.is_active()


def test_integer_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        1: [],
        2: [1],
        3: [1, 2],
    })
    sorter.prepare()

    assert sorter.get_ready() == (1,)

    sorter.done(1)
    assert sorter.get_ready() == (2,)

    sorter.done(2)
    assert sorter.get_ready() == (3,)


def test_repeated_done_calls_are_rejected():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    ready = sorter.get_ready()
    assert ready == ("A",)

    sorter.done(*ready)

    with pytest.raises(ValueError, match="already marked done"):
        sorter.done(*ready)


def test_done_without_arguments_does_not_change_state():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.is_active() is True

    sorter.done()

    assert sorter.is_active() is True
    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.is_active() is False


def test_graph_constructor_accepts_empty_predecessor_sequences():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": [],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")


def test_static_order_can_be_called_only_once_per_instance():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    assert list(sorter.static_order()) == ["A"]

    with pytest.raises(ValueError, match="cannot prepare"):
        list(sorter.static_order())


def test_static_order_duplicate_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A", "A")

    result = list(sorter.static_order())

    assert result == ["A", "B"]


def test_multiple_disjoint_cycles_raise_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "A": ["B"],
        "B": ["A"],
        "C": ["D"],
        "D": ["C"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) >= 3