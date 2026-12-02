import pytest

import subject_graphlib


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_empty_graph_from_empty_dict():
    sorter = subject_graphlib.TopologicalSorter({})
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done("a")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_add_nodes_with_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("c", "a", "b")
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    ready = sorter.get_ready()
    assert ready == ("a", "b")

    sorter.done(*ready)

    assert sorter.get_ready() == ("c",)
    assert sorter.is_active() is True

    sorter.done("c")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_graph_constructor():
    sorter = subject_graphlib.TopologicalSorter({
        "c": {"a", "b"},
        "a": set(),
        "b": set(),
    })
    sorter.prepare()

    ready = sorter.get_ready()
    assert set(ready) == {"a", "b"}

    sorter.done(*ready)

    assert sorter.get_ready() == ("c",)
    sorter.done("c")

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


def test_multiple_add_calls_union_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("target", "first")
    sorter.add("target", "second")
    sorter.prepare()

    assert sorter.get_ready() == ("first", "second")

    sorter.done("first")
    assert sorter.get_ready() == ()

    sorter.done("second")
    assert sorter.get_ready() == ("target",)

    sorter.done("target")
    assert not sorter.is_active()


def test_duplicate_predecessors_are_counted():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("target", "source", "source")
    sorter.prepare()

    assert sorter.get_ready() == ("source",)

    sorter.done("source")
    assert sorter.get_ready() == ("target",)

    sorter.done("target")
    assert not sorter.is_active()


def test_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.add("c")
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b", "c")
    sorter.done("a", "b", "c")

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_multi_level_dependency_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "a": set(),
        "b": {"a"},
        "c": {"b"},
        "d": {"c"},
    })
    sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.get_ready() == ("d",)

    sorter.done("d")
    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_ready_nodes_are_returned_only_once():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is False


def test_is_active_before_and_after_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.is_active() is True
    assert bool(sorter) is True

    sorter.get_ready()
    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_done_multiple_nodes_at_once():
    sorter = subject_graphlib.TopologicalSorter({
        "c": ["a", "b"],
        "a": [],
        "b": [],
    })
    sorter.prepare()

    ready = sorter.get_ready()
    sorter.done(*ready)

    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert not sorter.is_active()


def test_done_with_no_arguments():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done()

    assert sorter.is_active() is True


def test_done_unblocks_multiple_successors():
    sorter = subject_graphlib.TopologicalSorter({
        "root": [],
        "left": ["root"],
        "right": ["root"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("root",)
    sorter.done("root")

    assert sorter.get_ready() == ("left", "right")

    sorter.done("left", "right")
    assert not sorter.is_active()


def test_prepare_required_for_get_ready():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.get_ready()


def test_prepare_required_for_is_active():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.is_active()


def test_prepare_required_for_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done("a")


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after"):
        sorter.add("a")


def test_add_after_prepare_even_after_completion_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="Nodes cannot be added after"):
        sorter.add("b")


def test_prepare_twice_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        sorter.prepare()


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_not_yet_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'child' was not passed out"):
        sorter.done("child")


def test_done_node_before_get_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'a' was not passed out"):
        sorter.done("a")


def test_done_node_already_completed_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")


def test_done_node_twice_in_same_call_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a", "a")


def test_done_one_valid_then_invalid_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("a", "unknown")

    assert sorter._node2info["a"].npredecessors == -2
    assert sorter._node2info["b"].npredecessors == -1


def test_self_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert isinstance(exc_info.value, ValueError)
    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["a", "a"]


def test_two_node_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "b")
    sorter.add("b", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 3
    assert set(cycle[:-1]) == {"a", "b"}


def test_longer_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "b")
    sorter.add("b", "c")
    sorter.add("c", "d")
    sorter.add("d", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 5
    assert set(cycle[:-1]) == {"a", "b", "c", "d"}


def test_cycle_error_still_allows_processing_acyclic_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("independent")
    sorter.add("a", "b")
    sorter.add("b", "a")

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("independent",)

    sorter.done("independent")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_preserves_ready_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("root")
    sorter.add("a", "b")
    sorter.add("b", "a")

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("root",)


def test_acyclic_graph_with_multiple_branches():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": [],
        "c": ["a"],
        "d": ["a"],
        "e": ["b", "c"],
        "f": ["c", "d"],
    })
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c", "d")

    sorter.done("c", "d")
    assert sorter.get_ready() == ("e", "f")

    sorter.done("e", "f")
    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_static_order_simple_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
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


def test_static_order_respects_dependencies():
    sorter = subject_graphlib.TopologicalSorter({
        "a": [],
        "b": ["a"],
        "c": ["a"],
        "d": ["b", "c"],
    })

    order = list(sorter.static_order())

    assert order.index("a") < order.index("b")
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("d")
    assert order.index("c") < order.index("d")


def test_static_order_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ["b"],
        "b": ["a"],
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_can_only_be_used_once():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    assert list(sorter.static_order()) == ["a"]

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        list(sorter.static_order())


def test_hashable_non_string_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(3)
    sorter.add(1, 3)
    sorter.add((2, 4), 1)
    sorter.prepare()

    assert sorter.get_ready() == (3,)
    sorter.done(3)

    assert sorter.get_ready() == (1,)
    sorter.done(1)

    assert sorter.get_ready() == ((2, 4),)
    sorter.done((2, 4))

    assert not sorter.is_active()


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_graph_constructor_with_unhashable_node_raises_type_error():
    with pytest.raises(TypeError):
        subject_graphlib.TopologicalSorter({[]: []})


def test_class_is_generic_alias_subscriptable():
    alias = subject_graphlib.TopologicalSorter[int]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int,)


def test_cycle_error_is_value_error_subclass():
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_cycle_error_can_be_instantiated():
    error = subject_graphlib.CycleError("cycle detected")

    assert isinstance(error, ValueError)
    assert error.args == ("cycle detected",)