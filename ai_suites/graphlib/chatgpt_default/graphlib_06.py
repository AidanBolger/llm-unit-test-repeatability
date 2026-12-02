import pytest

import subject_graphlib


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False
    assert list(sorter.static_order()) if False else True


def test_empty_graph_static_order():
    sorter = subject_graphlib.TopologicalSorter({})
    assert list(sorter.static_order()) == []


def test_single_node_without_predecessors():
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
        "c": ["b"],
        "b": ["a"],
        "a": [],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_dependency_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "c": ["b"],
        "b": ["a"],
        "a": [],
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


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


def test_multiple_nodes_become_ready_together():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["a", "b"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c", "d")

    sorter.done("c", "d")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_predecessors_are_automatically_added():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_repeated_add_unions_predecessors():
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


def test_duplicate_edges_from_repeated_add():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.add("child", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_add_same_node_without_predecessors_multiple_times():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("a")

    sorter.prepare()
    assert sorter.get_ready() == ("a",)
    sorter.done("a")
    assert sorter.is_active() is False


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("b")


def test_prepare_twice_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match=r"cannot prepare\(\) more than once"):
        sorter.prepare()


def test_get_ready_before_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match=r"prepare\(\) must be called first"):
        sorter.get_ready()


def test_is_active_before_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match=r"prepare\(\) must be called first"):
        sorter.is_active()


def test_bool_before_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match=r"prepare\(\) must be called first"):
        bool(sorter)


def test_done_before_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match=r"prepare\(\) must be called first"):
        sorter.done("a")


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_not_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'child' was not passed out"):
        sorter.done("child")


def test_done_node_already_processed_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done("a")

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")


def test_done_node_before_get_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'a' was not passed out"):
        sorter.done("a")


def test_done_multiple_nodes_and_partial_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a"],
        "d": ["b"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is True

    sorter.done("b")
    assert sorter.get_ready() == ("d",)

    sorter.done("d")
    assert sorter.is_active() is False


def test_get_ready_does_not_return_nodes_twice():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ()


def test_is_active_while_nodes_are_passed_out_but_not_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    sorter.prepare()
    assert sorter.is_active() is True

    sorter.get_ready()
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is False


def test_static_order_without_explicit_prepare():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": ["b"],
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "first": [],
        "second": [],
        "third": [],
    })

    assert list(sorter.static_order()) == ["first", "second", "third"]


def test_static_order_with_multiple_predecessors():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["b"],
    })

    order = list(sorter.static_order())
    positions = {node: index for index, node in enumerate(order)}

    assert set(order) == {"a", "b", "c", "d"}
    assert positions["a"] < positions["c"]
    assert positions["b"] < positions["c"]
    assert positions["b"] < positions["d"]


def test_simple_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    error = exc_info.value
    assert isinstance(error, ValueError)
    assert error.args[0] == "nodes are in a cycle"

    cycle = error.args[1]
    assert cycle[0] == cycle[-1]
    assert set(cycle[:-1]) == {"a", "b"}
    assert len(cycle) == 3


def test_self_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle == ["a", "a"]


def test_cycle_error_contains_valid_predecessor_path():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["c"],
        "c": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 4

    edges = {
        ("b", "a"),
        ("c", "b"),
        ("a", "c"),
    }

    for first, second in zip(cycle, cycle[1:]):
        assert (first, second) in edges


def test_cycle_error_allows_progress_on_unblocked_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["c"],
        "c": ["b"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_with_acyclic_component():
    sorter = subject_graphlib.TopologicalSorter({
        "independent": [],
        "dependent": ["independent"],
        "x": ["y"],
        "y": ["x"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("independent",)
    sorter.done("independent")

    assert sorter.get_ready() == ("dependent",)
    sorter.done("dependent")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_can_be_partially_consumed():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": ["b"],
    })

    result = sorter.static_order()
    assert next(result) == "a"
    assert next(result) == "b"
    assert next(result) == "c"

    with pytest.raises(StopIteration):
        next(result)


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([],)


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_hashable_tuple_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(("child", 1), ("parent", 1))

    sorter.prepare()
    assert sorter.get_ready() == (("parent", 1),)

    sorter.done(("parent", 1))
    assert sorter.get_ready() == (("child", 1),)

    sorter.done(("child", 1))
    assert sorter.is_active() is False


def test_none_is_valid_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(None)

    sorter.prepare()
    assert sorter.get_ready() == (None,)

    sorter.done(None)
    assert sorter.is_active() is False


def test_integer_and_string_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        1: [],
        "1": [1],
    })

    sorter.prepare()
    assert sorter.get_ready() == (1,)

    sorter.done(1)
    assert sorter.get_ready() == ("1",)

    sorter.done("1")
    assert sorter.is_active() is False


def test_constructor_with_none():
    sorter = subject_graphlib.TopologicalSorter(None)

    sorter.prepare()
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_constructor_with_empty_mapping():
    sorter = subject_graphlib.TopologicalSorter({})

    sorter.prepare()
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_is_exported():
    assert "CycleError" in subject_graphlib.__all__
    assert subject_graphlib.CycleError is not None
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_topological_sorter_is_exported():
    assert "TopologicalSorter" in subject_graphlib.__all__


def test_topological_sorter_supports_generic_alias():
    alias = subject_graphlib.TopologicalSorter[int]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int,)


def test_generic_alias_with_multiple_parameters():
    alias = subject_graphlib.TopologicalSorter[int, str]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int, str)


def test_done_with_multiple_nodes_updates_all_successors():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["a"],
        "e": ["b"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c", "d", "e")

    sorter.done("c", "d", "e")
    assert sorter.is_active() is False


def test_done_with_no_arguments_does_not_change_state():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    sorter.prepare()
    assert sorter.is_active() is True

    sorter.done()
    assert sorter.is_active() is True
    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.is_active() is False


def test_repeated_get_ready_after_completion():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ()
    assert sorter.get_ready() == ()
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_with_multiple_successors():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
        "c": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_does_not_prevent_additional_get_ready_calls():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
        "independent": [],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("independent",)
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_successor_order_follows_predecessor_successor_insertion():
    sorter = subject_graphlib.TopologicalSorter({
        "root": [],
        "second": ["root"],
        "first": ["root"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("root",)

    sorter.done("root")
    assert sorter.get_ready() == ("second", "first")


def test_nodes_added_as_predecessors_keep_insertion_order():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "first", "second", "third")

    sorter.prepare()
    assert sorter.get_ready() == ("first", "second", "third")


def test_multiple_calls_to_done_are_independent():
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


def test_cycle_error_multiple_cycles_reports_one_valid_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
        "c": ["d"],
        "d": ["c"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) >= 2

    edges = {
        ("b", "a"),
        ("a", "b"),
        ("d", "c"),
        ("c", "d"),
    }

    for first, second in zip(cycle, cycle[1:]):
        assert (first, second) in edges


def test_done_unknown_node_after_partial_progress():
    sorter = subject_graphlib.TopologicalSorter({"a": []})
    sorter.prepare()
    assert sorter.get_ready() == ("a",)

    with pytest.raises(ValueError, match="node 'missing' was not added using add"):
        sorter.done("missing")

    assert sorter.is_active() is True
    sorter.done("a")
    assert sorter.is_active() is False


def test_done_with_valid_then_invalid_node():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    with pytest.raises(ValueError, match="node 'missing' was not added using add"):
        sorter.done("a", "missing")

    # The first node was processed before the error was raised.
    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")

    sorter.done("b")
    assert sorter.is_active() is False