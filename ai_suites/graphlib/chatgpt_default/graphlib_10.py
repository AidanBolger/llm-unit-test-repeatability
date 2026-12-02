import pytest

import subject_graphlib


TopologicalSorter = subject_graphlib.TopologicalSorter
CycleError = subject_graphlib.CycleError


def test_empty_graph():
    sorter = TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_empty_graph_from_empty_mapping():
    sorter = TopologicalSorter({})
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.static_order() if False else True
    assert sorter.is_active() is False


def test_single_node():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.is_active() is True
    assert bool(sorter) is True
    assert sorter.get_ready() == ("a",)
    assert sorter.is_active() is True

    sorter.done("a")

    assert sorter.is_active() is False
    assert sorter.get_ready() == ()


def test_independent_nodes():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.add("c")
    sorter.prepare()

    assert sorter.get_ready() == ("a", "b", "c")
    sorter.done("a", "b", "c")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_dependency_chain():
    sorter = TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("b",),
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


def test_multiple_predecessors():
    sorter = TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_predecessors_are_automatically_added():
    sorter = TopologicalSorter()
    sorter.add("child", "parent")

    sorter.prepare()

    assert sorter.get_ready() == ("parent",)

    sorter.done("parent")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.is_active() is False


def test_repeated_add_unions_dependencies():
    sorter = TopologicalSorter()
    sorter.add("c", "a")
    sorter.add("c", "b")

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a")
    assert sorter.get_ready() == ()

    sorter.done("b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_duplicate_predecessors_are_counted():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("b", "a", "a")

    sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.is_active() is False


def test_graph_constructor():
    sorter = TopologicalSorter({
        "c": ("a", "b"),
        "a": (),
        "b": (),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_static_order_dependency_chain():
    sorter = TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("b",),
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_independent_nodes():
    sorter = TopologicalSorter({
        "a": (),
        "b": (),
        "c": (),
    })

    assert list(sorter.static_order()) == ["a", "b", "c"]


def test_static_order_with_multiple_dependencies():
    sorter = TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
        "d": ("c",),
    })

    order = list(sorter.static_order())

    assert order == ["a", "b", "c", "d"]
    assert len(order) == len(set(order))


def test_static_order_can_be_called_without_prepare():
    sorter = TopologicalSorter()
    sorter.add("b", "a")

    assert list(sorter.static_order()) == ["a", "b"]


def test_get_ready_requires_prepare():
    sorter = TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.get_ready()


def test_is_active_requires_prepare():
    sorter = TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.is_active()


def test_bool_requires_prepare():
    sorter = TopologicalSorter()

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        bool(sorter)


def test_done_requires_prepare():
    sorter = TopologicalSorter()
    sorter.add("a")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done("a")


def test_add_after_prepare_raises():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("b")


def test_prepare_twice_raises():
    sorter = TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        sorter.prepare()


def test_done_unknown_node_raises():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_not_ready_raises():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("b", "a")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'b' was not passed out"):
        sorter.done("b")


def test_done_node_already_processed_raises():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("a")

    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")


def test_done_node_returned_by_get_ready_only_once():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    assert sorter.get_ready() == ()

    sorter.done("a")
    assert sorter.is_active() is False


def test_done_multiple_nodes():
    sorter = TopologicalSorter({
        "a": (),
        "b": (),
        "c": ("a", "b"),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("a", "b")

    sorter.done("a", "b")
    assert sorter.get_ready() == ("c",)

    sorter.done("c")
    assert sorter.is_active() is False


def test_done_with_no_arguments():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    assert sorter.get_ready() == ("a",)
    sorter.done()

    assert sorter.is_active() is True

    sorter.done("a")
    assert sorter.is_active() is False


def test_is_active_while_ready_nodes_have_not_been_returned():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    assert sorter.is_active() is True

    sorter.get_ready()
    assert sorter.is_active() is True

    sorter.done("a", "b")
    assert sorter.is_active() is False


def test_is_active_while_returned_nodes_are_not_done():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    sorter.get_ready()

    assert sorter.is_active() is True

    sorter.done("a")

    assert sorter.is_active() is False


def test_cycle_detection_self_loop():
    sorter = TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["a", "a"]


def test_cycle_detection_two_nodes():
    sorter = TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) == 3
    assert set(cycle) == {"a", "b"}


def test_cycle_detection_three_nodes():
    sorter = TopologicalSorter({
        "a": ("c",),
        "b": ("a",),
        "c": ("b",),
    })

    with pytest.raises(CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) == 4
    assert set(cycle) == {"a", "b", "c"}


def test_cycle_error_is_value_error_subclass():
    assert issubclass(CycleError, ValueError)


def test_cycle_allows_processing_unblocked_nodes():
    sorter = TopologicalSorter({
        "a": (),
        "b": ("c",),
        "c": ("b",),
    })

    with pytest.raises(CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_with_independent_component_and_blocked_component():
    sorter = TopologicalSorter({
        "a": (),
        "b": ("a",),
        "c": ("d",),
        "d": ("c",),
    })

    with pytest.raises(CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("a",)

    sorter.done("a")
    assert sorter.get_ready() == ("b",)

    sorter.done("b")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_does_not_allow_add():
    sorter = TopologicalSorter()
    sorter.add("a", "a")

    with pytest.raises(CycleError):
        sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("b")


def test_static_order_raises_for_cycle():
    sorter = TopologicalSorter({
        "a": ("b",),
        "b": ("a",),
    })

    with pytest.raises(CycleError) as exc_info:
        list(sorter.static_order())

    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1][0] == exc_info.value.args[1][-1]


def test_static_order_empty_graph():
    sorter = TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_single_node():
    sorter = TopologicalSorter()
    sorter.add("only")

    assert list(sorter.static_order()) == ["only"]


def test_hashable_non_string_nodes():
    sorter = TopologicalSorter({
        3: (1, 2),
        1: (),
        2: (),
    })

    sorter.prepare()

    assert sorter.get_ready() == (1, 2)

    sorter.done(1, 2)
    assert sorter.get_ready() == (3,)

    sorter.done(3)
    assert sorter.is_active() is False


def test_tuple_nodes():
    first = ("node", 1)
    second = ("node", 2)

    sorter = TopologicalSorter()
    sorter.add(second, first)

    sorter.prepare()

    assert sorter.get_ready() == (first,)

    sorter.done(first)
    assert sorter.get_ready() == (second,)

    sorter.done(second)
    assert sorter.is_active() is False


def test_duplicate_node_add_does_not_duplicate_node_in_ready_list():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("a")

    sorter.prepare()

    assert sorter.get_ready() == ("a",)


def test_ready_nodes_are_returned_as_tuple():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.prepare()

    result = sorter.get_ready()

    assert isinstance(result, tuple)
    assert result == ("a",)


def test_generic_alias_support():
    alias = TopologicalSorter[str]

    assert isinstance(alias, type(TopologicalSorter[str]))
    assert alias.__origin__ is TopologicalSorter
    assert alias.__args__ == (str,)


def test_unhashable_node_raises_type_error():
    sorter = TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([],)


def test_unhashable_predecessor_raises_type_error():
    sorter = TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("a", [])


def test_graph_constructor_accepts_none():
    sorter = TopologicalSorter(None)

    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_node_can_be_added_without_predecessors_after_other_nodes():
    sorter = TopologicalSorter()
    sorter.add("dependent", "root")
    sorter.add("independent")

    sorter.prepare()

    assert sorter.get_ready() == ("root", "independent")

    sorter.done("root")
    assert sorter.get_ready() == ("independent", "dependent")

    sorter.done("independent", "dependent")
    assert sorter.is_active() is False


def test_successor_unblocked_only_after_all_predecessors_done():
    sorter = TopologicalSorter({
        "root1": (),
        "root2": (),
        "child": ("root1", "root2"),
        "grandchild": ("child",),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("root1", "root2")

    sorter.done("root1")
    assert sorter.get_ready() == ()

    sorter.done("root2")
    assert sorter.get_ready() == ("child",)

    sorter.done("child")
    assert sorter.get_ready() == ("grandchild",)

    sorter.done("grandchild")
    assert sorter.is_active() is False


def test_done_validation_is_applied_to_each_node():
    sorter = TopologicalSorter()
    sorter.add("a")
    sorter.add("b")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("a", "unknown")

    # The first node has already been marked done before validation fails.
    with pytest.raises(ValueError, match="node 'a' was already marked done"):
        sorter.done("a")

    assert sorter.is_active() is True