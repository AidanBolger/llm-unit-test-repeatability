import pytest
import subject_graphlib


def test_public_exports():
    assert set(subject_graphlib.__all__) == {"TopologicalSorter", "CycleError"}
    assert isinstance(subject_graphlib.CycleError, type)
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False
    assert sorter.static_order if callable(sorter.static_order) else False


def test_empty_graph_static_order():
    sorter = subject_graphlib.TopologicalSorter({})
    assert list(sorter.static_order()) == []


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


def test_repeated_add_unions_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("c", "a")
    sorter.add("c", "b")

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")


def test_duplicate_predecessors_are_counted():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b", "a", "a")

    sorter.prepare()
    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.is_active() is False


def test_predecessors_are_automatically_added():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")


def test_add_node_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    sorter.prepare()
    assert sorter.get_ready() == ("a",)


def test_add_same_node_without_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("a")

    sorter.prepare()
    assert sorter.get_ready() == ("a",)


def test_static_order_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "b": ["a"],
        "c": ["b"],
        "d": ["c"],
    })

    assert list(sorter.static_order()) == ["a", "b", "c", "d"]


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": [],
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_with_multiple_dependencies():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
        "d": ["a"],
        "e": ["c", "d"],
    })

    order = list(sorter.static_order())
    positions = {node: index for index, node in enumerate(order)}

    assert set(order) == {"a", "b", "c", "d", "e"}
    assert positions["a"] < positions["c"]
    assert positions["b"] < positions["c"]
    assert positions["a"] < positions["d"]
    assert positions["c"] < positions["e"]
    assert positions["d"] < positions["e"]


def test_prepare_required_for_get_ready():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.get_ready()


def test_prepare_required_for_is_active():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.is_active()


def test_prepare_required_for_bool():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        bool(sorter)


def test_prepare_required_for_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done("a")


def test_cannot_add_after_prepare():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("b")


def test_cannot_prepare_twice():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        sorter.prepare()


def test_done_unknown_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_that_is_not_ready():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'b' was not passed out"):
        sorter.done("b")


def test_done_node_already_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()
    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")


def test_done_node_that_was_not_passed_out():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'a' was not passed out"):
        sorter.done("a")


def test_done_multiple_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a", "b"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_get_ready_returns_tuple():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    result = sorter.get_ready()
    assert isinstance(result, tuple)
    assert result == ("a",)


def test_get_ready_clears_returned_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()


def test_active_while_nodes_are_ready():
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


def test_active_when_new_nodes_become_ready():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    assert sorter.is_active() is True
    assert sorter.get_ready() == ("b",)


def test_cycle_error_is_value_error():
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_self_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert str(exc_info.value) == "nodes are in a cycle"
    cycle = exc_info.value.args[1]
    assert cycle == ["a", "a"]


def test_two_node_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 3
    assert set(cycle[:-1]) == {"a", "b"}


def test_cycle_error_reports_closed_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["c"],
        "b": ["a"],
        "c": ["b"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 4
    assert set(cycle[:-1]) == {"a", "b", "c"}


def test_cycle_error_cycle_edges_follow_predecessor_relationship():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["c"],
        "b": ["a"],
        "c": ["b"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    graph = {
        "a": {"c"},
        "b": {"a"},
        "c": {"b"},
    }

    for current, following in zip(cycle, cycle[1:]):
        assert following in graph[current]


def test_cycle_allows_processing_unblocked_nodes():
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


def test_cycle_with_independent_component():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["c"],
        "c": ["b"],
        "d": [],
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    ready = sorter.get_ready()
    assert ready == ("a", "d")

    sorter.done(*ready)
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_does_not_require_manual_prepare():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })

    assert list(sorter.static_order()) == ["a", "b"]


def test_static_order_empty_graph():
    assert list(subject_graphlib.TopologicalSorter().static_order()) == []


def test_static_order_with_duplicate_dependencies():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a", "a"],
    })

    assert list(sorter.static_order()) == ["a", "b"]


def test_hashable_non_string_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        1: [],
        2: [1],
        3: [2],
    })

    assert list(sorter.static_order()) == [1, 2, 3]


def test_tuple_nodes():
    first = ("first", 1)
    second = ("second", 2)

    sorter = subject_graphlib.TopologicalSorter({
        first: [],
        second: [first],
    })

    assert list(sorter.static_order()) == [first, second]


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_unhashable_graph_key_raises_type_error():
    with pytest.raises(TypeError):
        subject_graphlib.TopologicalSorter({[]: []})


def test_graph_constructor_with_none():
    sorter = subject_graphlib.TopologicalSorter(None)

    sorter.prepare()
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_graph_constructor_with_empty_mapping():
    sorter = subject_graphlib.TopologicalSorter({})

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


def test_class_subscription_returns_generic_alias():
    from types import GenericAlias

    alias = subject_graphlib.TopologicalSorter[int]

    assert isinstance(alias, GenericAlias)
    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int,)


def test_cycle_error_args_contain_message_and_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert len(exc_info.value.args) == 2
    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["a", "a"]


def test_invalid_done_batch_can_process_prior_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    with pytest.raises(ValueError, match="node 'missing' was not added"):
        sorter.done("a", "missing")

    # done() processes nodes sequentially, so "a" remains completed.
    assert sorter._node2info["a"].npredecessors == -2


def test_ready_nodes_are_returned_only_once():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()

    sorter.done("a")
    assert sorter.get_ready() == ("b",)
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ()


def test_diamond_dependency_graph():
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