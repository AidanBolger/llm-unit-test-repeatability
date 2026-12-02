import pytest

import subject_graphlib


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.get_ready()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.is_active()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done()

    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    sorter.prepare()

    assert sorter.is_active() is True
    assert bool(sorter) is True
    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done("a")

    assert sorter.is_active() is False
    assert sorter.get_ready() == ()


def test_simple_dependency_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "b": ["a"],
        "c": ["b"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_multiple_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.add("c")

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b", "c")
    sorter.done("a", "b", "c")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_multiple_predecessors():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_add_automatically_creates_predecessor_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")

    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_add_same_node_multiple_times_unions_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "first")
    sorter.add("child", "second")

    sorter.prepare()

    assert sorter.get_ready() == ("first", "second")

    sorter.done("first")
    assert sorter.get_ready() == ()

    sorter.done("second")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_duplicate_predecessor_is_counted_twice():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent", "parent")

    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_done_multiple_ready_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["a"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")

    assert sorter.get_ready() == ("d", "c")

    sorter.done("d", "c")
    assert sorter.is_active() is False


def test_ready_nodes_are_returned_only_once():
    sorter = subject_graphlib.TopologicalSorter({"b": ["a"]})

    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()

    sorter.done("a")
    assert sorter.get_ready() == ("b",)
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ()


def test_is_active_tracks_unprocessed_passed_out_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")

    sorter.prepare()

    assert sorter.is_active() is True

    sorter.get_ready()
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is True

    sorter.done("b")
    assert sorter.is_active() is False


def test_bool_matches_is_active():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError):
        bool(sorter)

    sorter.prepare()
    assert bool(sorter) is True

    sorter.get_ready()
    assert bool(sorter) is True

    sorter.done("a")
    assert bool(sorter) is False


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("a")


def test_prepare_twice_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        sorter.prepare()


def test_done_before_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done("a")


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_not_yet_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter({"b": ["a"]})
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'b' was not passed out"):
        sorter.done("b")


def test_done_node_already_processed_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")


def test_done_node_not_passed_out_even_if_ready_list_contains_it():
    sorter = subject_graphlib.TopologicalSorter({"b": ["a"]})
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'b' was not passed out"):
        sorter.done("b")


def test_cycle_error_is_value_error_subclass():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert isinstance(exc_info.value, ValueError)
    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert len(exc_info.value.args[1]) >= 2
    assert exc_info.value.args[1][0] == exc_info.value.args[1][-1]


def test_cycle_error_contains_valid_cycle_edges():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["c"],
        "c": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]

    edges = {
        ("b", "a"),
        ("c", "b"),
        ("a", "c"),
    }

    for first, second in zip(cycle, cycle[1:]):
        assert (first, second) in edges


def test_cycle_error_allows_processing_unblocked_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["c"],
        "c": ["b"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done("a")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_allows_processing_nodes_before_cycle_blocks_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": ["d"],
        "d": ["c"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_simple_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "b": ["a"],
        "c": ["b"],
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": [],
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_multiple_dependencies():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["b"],
    })

    order = list(sorter.static_order())

    assert set(order) == {"a", "b", "c", "d"}
    assert len(order) == 4
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("c")
    assert order.index("b") < order.index("d")


def test_static_order_automatically_includes_predecessors():
    sorter = subject_graphlib.TopologicalSorter({"child": ["parent"]})

    order = list(sorter.static_order())

    assert order == ["parent", "child"]


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_can_only_be_started_once():
    sorter = subject_graphlib.TopologicalSorter({"a": []})

    assert list(sorter.static_order()) == []

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        list(sorter.static_order())


def test_static_order_is_a_generator():
    sorter = subject_graphlib.TopologicalSorter({"a": []})

    result = sorter.static_order()

    assert iter(result) is result
    assert next(result) == "a"

    with pytest.raises(StopIteration):
        next(result)


def test_static_order_partial_iteration():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })

    result = sorter.static_order()

    assert next(result) == "a"
    assert next(result) == "b"

    with pytest.raises(StopIteration):
        next(result)


def test_hashable_nodes_with_different_types():
    sorter = subject_graphlib.TopologicalSorter({
        1: [],
        "one": [1],
        (2, 3): ["one"],
    })

    order = list(sorter.static_order())

    assert order == [1, "one", (2, 3)]


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([],)


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_graph_constructor_with_empty_mapping():
    sorter = subject_graphlib.TopologicalSorter({})

    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_graph_constructor_with_none():
    sorter = subject_graphlib.TopologicalSorter(None)

    sorter.prepare()

    assert sorter.get_ready() == ()


def test_graph_constructor_preserves_insertion_order():
    sorter = subject_graphlib.TopologicalSorter({
        "first": [],
        "second": [],
        "third": [],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("first", "second", "third")


def test_self_referencing_node_is_a_cycle():
    sorter = subject_graphlib.TopologicalSorter({"a": ["a"]})

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[1] == ["a", "a"]


def test_class_getitem_returns_generic_alias():
    alias = subject_graphlib.TopologicalSorter[int]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int,)


def test_cycle_error_can_be_instantiated():
    error = subject_graphlib.CycleError("cycle detected")

    assert isinstance(error, ValueError)
    assert str(error) == "cycle detected"
    assert error.args == ("cycle detected",)


def test_done_with_no_arguments_does_not_change_state():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done()

    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is False


def test_ready_successors_are_collected_when_multiple_predecessors_finish():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["a", "b"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c", "d")

    sorter.done("c", "d")
    assert sorter.is_active() is False


def test_repeated_done_argument_raises_after_first_occurrence():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a", "a")

    assert sorter._node2info["a"].npredecessors == -2


def test_graph_with_shared_predecessor():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": ["a"],
        "d": ["b", "c"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b", "c")

    sorter.done("b")
    assert sorter.get_ready() == ()

    sorter.done("c")
    assert sorter.get_ready() == ("d",)

    sorter.done("d")
    assert sorter.is_active() is False


def test_graph_with_disconnected_components():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": [],
        "d": ["c"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "c")

    sorter.done("a", "c")
    assert sorter.get_ready() == ("b", "d")

    sorter.done("b", "d")
    assert sorter.is_active() is False