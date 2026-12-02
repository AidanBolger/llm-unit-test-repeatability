import pytest

import subject_graphlib


def test_public_exports():
    assert subject_graphlib.__all__ == ["TopologicalSorter", "CycleError"]
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    with pytest.raises(ValueError, match="prepare"):
        sorter.get_ready()
    with pytest.raises(ValueError, match="prepare"):
        sorter.is_active()
    with pytest.raises(ValueError, match="prepare"):
        sorter.done()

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
    sorter.add("a")

    sorter.prepare()
    assert sorter.is_active()
    assert bool(sorter)

    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()
    assert sorter.is_active()

    sorter.done("a")
    assert not sorter.is_active()
    assert sorter.get_ready() == ()


def test_graph_constructor_and_dependency_order():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("a",),
        "d": ("b", "c"),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    ready = sorter.get_ready()
    assert ready == ("b", "c")

    sorter.done(*ready)
    assert sorter.get_ready() == ("d",)

    sorter.done("d")
    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_predecessors_are_automatically_added():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert not sorter.is_active()


def test_add_multiple_times_unions_predecessors():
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


def test_add_node_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")


def test_duplicate_predecessors_are_counted():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ()

    sorter.done("parent") if False else None
    with pytest.raises(ValueError, match="already marked done"):
        sorter.done("parent")

    assert sorter.is_active() is True

    # Both predecessor edges must be processed before the child becomes ready.
    # Duplicate edges are both decremented by the same completion.
    assert sorter._node2info["child"].npredecessors == 1


def test_multiple_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "x": (),
        "y": (),
        "z": (),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("x", "y", "z")
    sorter.done("x", "y", "z")
    assert not sorter.is_active()


def test_done_multiple_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")
    sorter.done("a", "b")
    assert sorter.get_ready() == ("c",)
    sorter.done("c")
    assert not sorter.is_active()


def test_get_ready_returns_tuple_and_clears_ready_list():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(1)
    sorter.add(2)

    sorter.prepare()
    ready = sorter.get_ready()

    assert isinstance(ready, tuple)
    assert ready == (1, 2)
    assert sorter.get_ready() == ()


def test_is_active_before_all_ready_nodes_are_passed_out():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")

    sorter.prepare()
    assert sorter.is_active()
    assert sorter.get_ready() == ("a", "b")
    assert sorter.is_active()

    sorter.done("a")
    assert sorter.is_active()

    sorter.done("b")
    assert not sorter.is_active()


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


def test_done_before_prepare_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare"):
        sorter.done("a")


def test_get_ready_before_prepare_raises():
    sorter = subject_graphlib.TopologicalSorter()
    with pytest.raises(ValueError, match="prepare"):
        sorter.get_ready()


def test_is_active_before_prepare_raises():
    sorter = subject_graphlib.TopologicalSorter()
    with pytest.raises(ValueError, match="prepare"):
        sorter.is_active()


def test_add_after_prepare_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot be added"):
        sorter.add("b")


def test_prepare_twice_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="more than once"):
        sorter.prepare()


def test_done_unknown_node_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="was not added"):
        sorter.done("unknown")


def test_done_node_not_yet_passed_out_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b", "a")
    sorter.prepare()

    with pytest.raises(ValueError, match="not passed out"):
        sorter.done("b")


def test_done_node_already_marked_done_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()
    sorter.get_ready()

    sorter.done("a")

    with pytest.raises(ValueError, match="already marked done"):
        sorter.done("a")


def test_done_node_still_waiting_on_predecessor_raises():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("root")
    sorter.add("child", "root")
    sorter.prepare()

    with pytest.raises(ValueError, match="not passed out"):
        sorter.done("child")


def test_done_partially_valid_arguments():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="was not added"):
        sorter.done("a", "missing")

    # The first node is processed before the invalid second node is encountered.
    with pytest.raises(ValueError, match="already marked done"):
        sorter.done("a")


def test_cycle_detection_self_loop():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["a", "a"]


def test_cycle_detection_two_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 3
    assert set(cycle[:-1]) == {"a", "b"}


def test_cycle_detection_three_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("c",),
        "b": ("a",),
        "c": ("b",),
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]
    assert cycle[0] == cycle[-1]
    assert len(cycle) == 4
    assert set(cycle[:-1]) == {"a", "b", "c"}


def test_cycle_error_is_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(ValueError) as exc_info:
        sorter.prepare()

    assert isinstance(exc_info.value, subject_graphlib.CycleError)


def test_cycle_allows_processing_unblocked_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "independent": (),
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("independent",)
    sorter.done("independent")

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_cycle_with_downstream_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
        "c": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_static_order_simple_graph():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("a",),
        "d": ("b", "c"),
    })

    order = list(sorter.static_order())

    assert order[0] == "a"
    assert set(order) == {"a", "b", "c", "d"}
    assert order.index("a") < order.index("b")
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("d")
    assert order.index("c") < order.index("d")


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    assert list(sorter.static_order()) == []


def test_static_order_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("only")

    assert list(sorter.static_order()) == ["only"]


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": (),
        "c": (),
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_raises_on_cycle():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_uses_prepare_and_consumes_sorter():
    sorter = subject_graphlib.TopologicalSorter({"a": ()})

    assert list(sorter.static_order()) == ["a"]
    assert not sorter.is_active()

    with pytest.raises(ValueError, match="more than once"):
        sorter.prepare()


def test_static_order_is_lazy():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
    })

    iterator = sorter.static_order()

    # The generator does not prepare the graph until iteration begins.
    sorter.add("c")
    assert list(iterator) == ["a", "c", "b"]


def test_hashable_non_string_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        1: (),
        2: (1,),
        3: (2,),
    })

    sorter.prepare()
    assert sorter.get_ready() == (1,)
    sorter.done(1)
    assert sorter.get_ready() == (2,)
    sorter.done(2)
    assert sorter.get_ready() == (3,)
    sorter.done(3)
    assert not sorter.is_active()


def test_tuple_nodes():
    first = ("node", 1)
    second = ("node", 2)

    sorter = subject_graphlib.TopologicalSorter({
        first: (),
        second: (first,),
    })

    sorter.prepare()
    assert sorter.get_ready() == (first,)
    sorter.done(first)
    assert sorter.get_ready() == (second,)


def test_unhashable_node_raises():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("node", [])


def test_generic_alias_subscription():
    alias = subject_graphlib.TopologicalSorter[str]

    assert isinstance(alias, type)
    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (str,)


def test_cycle_error_can_be_caught_and_sorter_cannot_be_modified():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
        "free": (),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    with pytest.raises(ValueError, match="cannot be added"):
        sorter.add("new")

    assert sorter.get_ready() == ("free",)
    sorter.done("free")
    assert sorter.get_ready() == ()


def test_duplicate_successors_from_repeated_add():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.add("child", "parent")

    sorter.prepare()
    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ()

    # The duplicate predecessor edges are both decremented when parent is done.
    assert sorter._node2info["child"].npredecessors == 0
    assert sorter._node2info["child"].npredecessors != -1