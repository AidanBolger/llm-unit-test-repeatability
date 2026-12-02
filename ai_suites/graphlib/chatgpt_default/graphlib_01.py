import pytest

import subject_graphlib


def test_public_exports():
    assert subject_graphlib.__all__ == ["TopologicalSorter", "CycleError"]
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_empty_dictionary_graph():
    sorter = subject_graphlib.TopologicalSorter({})
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_single_node_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.is_active()
    assert bool(sorter) is True
    assert sorter.get_ready() == ("a",)
    assert sorter.is_active()

    sorter.done("a")

    assert sorter.is_active() is False
    assert sorter.get_ready() == ()


def test_constructor_graph_and_topological_order():
    sorter = subject_graphlib.TopologicalSorter({
        "c": {"a", "b"},
        "a": set(),
        "b": set(),
        "d": {"c"},
    })

    order = list(sorter.static_order())

    assert set(order) == {"a", "b", "c", "d"}
    assert order.index("a") < order.index("c")
    assert order.index("b") < order.index("c")
    assert order.index("c") < order.index("d")


def test_static_order_simple_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("b",),
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_independent_nodes_preserves_insertion_order():
    sorter = subject_graphlib.TopologicalSorter({
        "first": (),
        "second": (),
        "third": (),
    })

    assert list(sorter.static_order()) == ["first", "second", "third"]


def test_get_ready_returns_all_initially_ready_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.add("c", "a", "b")
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")
    assert sorter.get_ready() == ()

    sorter.done("a", "b")

    assert sorter.get_ready() == ("c",)


def test_successors_become_ready_after_all_predecessors_are_done():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
    })
    sorter.prepare()

    ready = sorter.get_ready()
    assert ready == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_multiple_generations_of_ready_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("a",),
        "d": ("b", "c"),
        "e": ("d",),
    })
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done("a")

    assert sorter.get_ready() == ("b", "c")
    sorter.done("b", "c")

    assert sorter.get_ready() == ("d",)
    sorter.done("d")

    assert sorter.get_ready() == ("e",)
    sorter.done("e")

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_add_predecessor_automatically_adds_unknown_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)


def test_add_same_node_multiple_times_unions_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "a")
    sorter.add("child", "b")
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("child",)


def test_duplicate_predecessor_is_counted_correctly():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent", "parent")
    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")

    # Both duplicate edges are processed, so the child becomes ready.
    assert sorter.get_ready() == ("child",)


def test_duplicate_node_addition_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)


def test_done_multiple_nodes_at_once():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
        "d": ("a", "b"),
    })
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")
    sorter.done("a", "b")

    assert sorter.get_ready() == ("c", "d")


def test_is_active_tracks_ready_and_unfinished_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.is_active()
    assert bool(sorter)

    assert sorter.get_ready() == ("a",)

    # A node passed out but not marked done keeps the sorter active.
    assert sorter.is_active()

    sorter.done("a")

    assert not sorter.is_active()
    assert not bool(sorter)


def test_is_active_with_newly_unblocked_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
    })
    sorter.prepare()

    assert sorter.is_active()
    sorter.get_ready()
    assert sorter.is_active()

    sorter.done("a")

    # The successor is ready even though the first node is finished.
    assert sorter.is_active()
    assert sorter.get_ready() == ("b",)
    assert sorter.is_active()

    sorter.done("b")
    assert not sorter.is_active()


def test_done_accepts_no_arguments():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done()

    assert sorter.is_active()
    sorter.done("a")
    assert not sorter.is_active()


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after"):
        sorter.add("a")


def test_prepare_more_than_once_raises_value_error():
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

    with pytest.raises(ValueError, match="was not added using add"):
        sorter.done("unknown")


def test_done_node_not_yet_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
    })
    sorter.prepare()

    with pytest.raises(ValueError, match="was not passed out"):
        sorter.done("b")


def test_done_node_already_processed_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="was already marked done"):
        sorter.done("a")


def test_done_node_not_passed_out_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="was not passed out"):
        sorter.done("a")


def test_done_node_from_later_ready_batch_before_get_ready_raises():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
    })
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    # b is ready internally but has not yet been returned by get_ready().
    with pytest.raises(ValueError, match="was not passed out"):
        sorter.done("b")


def test_done_valid_node_followed_by_invalid_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    with pytest.raises(ValueError, match="was not added using add"):
        sorter.done("a", "unknown")

    # Processing a occurs before the invalid node is encountered.
    with pytest.raises(ValueError, match="was already marked done"):
        sorter.done("a")

    sorter.done("b")
    assert not sorter.is_active()


def test_simple_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert str(exc_info.value) == "nodes are in a cycle"
    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert set(cycle[:-1]) == {"a", "b"}


def test_cycle_error_is_value_error_subclass():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("a",),
    })

    with pytest.raises(ValueError) as exc_info:
        sorter.prepare()

    assert isinstance(exc_info.value, subject_graphlib.CycleError)
    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["a", "a"]


def test_self_loop_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[1] == ["a", "a"]


def test_cycle_error_contains_valid_predecessor_path():
    graph = {
        "a": ("c",),
        "b": ("a",),
        "c": ("b",),
    }
    sorter = subject_graphlib.TopologicalSorter(graph)

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]

    for current, following in zip(cycle, cycle[1:]):
        assert following in graph[current]


def test_cycle_with_independent_acyclic_nodes_allows_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("c",),
        "c": ("b",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.is_active()

    sorter.done("a")

    assert sorter.get_ready() == ()
    assert sorter.is_active()


def test_cycle_with_acyclic_prefix_allows_progress():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("b", "d"),
        "d": ("c",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done("a")

    assert sorter.get_ready() == ("b",)
    sorter.done("b")

    assert sorter.get_ready() == ()
    assert sorter.is_active()


def test_static_order_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_can_be_iterated_without_manual_prepare():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("a",),
    })

    result = list(sorter.static_order())

    assert result[0] == "a"
    assert set(result) == {"a", "b", "c"}
    assert result.index("a") < result.index("b")
    assert result.index("a") < result.index("c")


def test_static_order_generator_prepares_on_first_iteration():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")

    generator = sorter.static_order()

    assert next(generator) == "a"

    with pytest.raises(ValueError, match="Nodes cannot be added after"):
        sorter.add("b")


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_disconnected_components():
    sorter = subject_graphlib.TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": (),
        "d": ("c",),
    })

    order = list(sorter.static_order())

    assert set(order) == {"a", "b", "c", "d"}
    assert order.index("a") < order.index("b")
    assert order.index("c") < order.index("d")


def test_hashable_tuple_nodes():
    first = ("group", 1)
    second = ("group", 2)

    sorter = subject_graphlib.TopologicalSorter({
        second: (first,),
        first: (),
    })

    assert list(sorter.static_order()) == [first, second]


def test_integer_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        3: (1, 2),
        1: (),
        2: (),
    })

    order = list(sorter.static_order())

    assert set(order) == {1, 2, 3}
    assert order.index(1) < order.index(3)
    assert order.index(2) < order.index(3)


def test_none_is_valid_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(None)
    sorter.add("child", None)

    assert list(sorter.static_order()) == [None, "child"]


def test_nodes_with_equal_hash_and_equality_are_same_node():
    class EqualNode:
        def __init__(self, value):
            self.value = value

        def __hash__(self):
            return hash(self.value)

        def __eq__(self, other):
            return isinstance(other, EqualNode) and self.value == other.value

    first = EqualNode(1)
    equivalent = EqualNode(1)
    child = EqualNode(2)

    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(first)
    sorter.add(child, equivalent)

    sorter.prepare()

    ready = sorter.get_ready()
    assert len(ready) == 1
    assert ready[0] is first

    sorter.done(first)

    ready = sorter.get_ready()
    assert len(ready) == 1
    assert ready[0] is child


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_generic_alias_support():
    alias = subject_graphlib.TopologicalSorter[str]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (str,)


def test_cycle_error_can_be_caught_as_value_error():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(ValueError):
        sorter.prepare()


def test_graph_with_multiple_independent_roots():
    sorter = subject_graphlib.TopologicalSorter({
        "root1": (),
        "root2": (),
        "root3": (),
        "child": ("root1", "root2", "root3"),
    })
    sorter.prepare()

    assert sorter.get_ready() == ("root1", "root2", "root3")

    sorter.done("root1", "root2")
    assert sorter.get_ready() == ()

    sorter.done("root3")
    assert sorter.get_ready() == ("child",)


def test_node_can_have_multiple_successors():
    sorter = subject_graphlib.TopologicalSorter({
        "root": (),
        "left": ("root",),
        "right": ("root",),
        "bottom": ("left", "right"),
    })
    sorter.prepare()

    assert sorter.get_ready() == ("root",)
    sorter.done("root")

    assert sorter.get_ready() == ("left", "right")
    sorter.done("left", "right")

    assert sorter.get_ready() == ("bottom",)


def test_get_ready_does_not_return_same_nodes_twice():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b", "a")
    sorter.prepare()

    first = sorter.get_ready()

    assert first == ("a",)
    assert sorter.get_ready() == ()

    sorter.done("a")

    second = sorter.get_ready()

    assert second == ("b",)
    assert sorter.get_ready() == ()


def test_repeated_done_call_after_batch_processing():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a", "b")

    with pytest.raises(ValueError, match="was already marked done"):
        sorter.done("a", "b")


def test_cycle_does_not_allow_getting_blocked_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
        "c": ("b",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active()


def test_predecessor_only_node_is_available_to_done():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("child", "parent")
    sorter.prepare()

    assert sorter.get_ready() == ("parent",)
    sorter.done("parent")

    assert sorter.get_ready() == ("child",)
    sorter.done("child")

    assert not sorter.is_active()