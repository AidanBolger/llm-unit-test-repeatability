import pytest

import subject_graphlib


def test_public_api():
    assert subject_graphlib.__all__ == ["TopologicalSorter", "CycleError"]
    assert isinstance(subject_graphlib.CycleError, type)
    assert issubclass(subject_graphlib.CycleError, ValueError)
    assert subject_graphlib.TopologicalSorter[int] == subject_graphlib.TopologicalSorter[int]


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_empty_graph_from_mapping():
    sorter = subject_graphlib.TopologicalSorter({})
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert not sorter.is_active()


def test_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.is_active()
    assert sorter.get_ready() == ("A",)
    assert sorter.is_active()

    sorter.done("A")

    assert not sorter.is_active()
    assert sorter.get_ready() == ()


def test_multiple_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")
    sorter.add("C")
    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "C")

    sorter.done("A", "B", "C")

    assert not sorter.is_active()
    assert sorter.get_ready() == ()


def test_simple_dependency_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("B",),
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
    assert not sorter.is_active()


def test_branching_graph():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("A",),
        "D": ("B", "C"),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.get_ready() == ("B", "C")

    sorter.done("B")
    assert sorter.get_ready() == ()

    sorter.done("C")
    assert sorter.get_ready() == ("D",)

    sorter.done("D")
    assert not sorter.is_active()


def test_graph_with_multiple_roots():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": (),
        "C": ("A", "B"),
        "D": ("B",),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C", "D")

    sorter.done("C", "D")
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


def test_add_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)


def test_repeated_add_unions_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("C", "A")
    sorter.add("C", "B")
    sorter.add("A")
    sorter.add("B")

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert not sorter.is_active()


def test_duplicate_predecessor_is_counted_twice():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A", "A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert not sorter.is_active()


def test_duplicate_predecessor_across_add_calls():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("B", "A")
    sorter.add("B", "A")
    sorter.add("A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert not sorter.is_active()


def test_done_multiple_nodes_at_once():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": (),
        "C": ("A", "B"),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("A", "B")

    sorter.done("A", "B")

    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert not sorter.is_active()


def test_get_ready_does_not_return_nodes_twice():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
    })

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.get_ready() == ()

    sorter.done("A")

    assert sorter.get_ready() == ("B",)
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ()


def test_is_active_before_and_after_get_ready():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.is_active() is True

    assert sorter.get_ready() == ("A",)
    assert sorter.is_active() is True

    sorter.done("A")
    assert sorter.is_active() is False


def test_bool_reflects_is_active():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert bool(sorter) is True

    sorter.get_ready()
    assert bool(sorter) is True

    sorter.done("A")
    assert bool(sorter) is False


def test_static_order_simple_chain():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("B",),
    })

    assert list(sorter.static_order()) == ["A", "B", "C"]


def test_static_order_branching_graph():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("A",),
        "D": ("B", "C"),
    })

    order = list(sorter.static_order())

    assert order[0] == "A"
    assert set(order) == {"A", "B", "C", "D"}
    assert order.index("A") < order.index("B")
    assert order.index("A") < order.index("C")
    assert order.index("B") < order.index("D")
    assert order.index("C") < order.index("D")


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": (),
        "C": (),
    })

    assert list(sorter.static_order()) == ["A", "B", "C"]


def test_static_order_can_be_called_without_manual_prepare():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("B", "A")

    assert list(sorter.static_order()) == ["A", "B"]


def test_static_order_marks_sorter_finished():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    assert list(sorter.static_order()) == ["A"]
    assert not sorter.is_active()

    with pytest.raises(ValueError):
        sorter.add("B")


def test_prepare_required_for_get_ready():
    sorter = subject_graphlib.TopologicalSorter()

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
    sorter.add("A")

    with pytest.raises(ValueError, match="prepare\\(\\) must be called first"):
        sorter.done("A")


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("A")


def test_add_after_prepare_even_when_prepare_detected_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("C")


def test_prepare_more_than_once_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="cannot prepare\\(\\) more than once"):
        sorter.prepare()


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_not_yet_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'B' was not passed out"):
        sorter.done("B")


def test_done_node_already_marked_done_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    sorter.get_ready()
    sorter.done("A")

    with pytest.raises(ValueError, match="node 'A' was already marked done"):
        sorter.done("A")


def test_done_node_returned_by_get_ready_only_once():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'A' was not passed out"):
        sorter.done("A")


def test_done_multiple_nodes_stops_at_invalid_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")
    sorter.prepare()

    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'missing' was not added using add"):
        sorter.done("A", "missing", "B")

    assert sorter._node2info["A"].npredecessors == -2
    assert sorter._node2info["B"].npredecessors == -1


def test_cycle_error_is_value_error_subclass():
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_simple_two_node_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    error = exc_info.value

    assert isinstance(error, ValueError)
    assert error.args[0] == "nodes are in a cycle"
    assert error.args[1] == ["A", "B", "A"]


def test_self_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "A")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["A", "A"]


def test_cycle_error_contains_valid_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "C")
    sorter.add("B", "A")
    sorter.add("C", "B")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) >= 2

    for predecessor, successor in zip(cycle, cycle[1:]):
        assert predecessor in sorter._node2info[successor].successors


def test_cycle_error_preserves_progress_for_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "C")
    sorter.add("C", "B")

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_with_unblocked_branch():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("D",),
        "D": ("C",),
    })

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ("B",)
    sorter.done("B")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_partial_progress_before_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "C")
    sorter.add("C", "B")

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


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
        subject_graphlib.TopologicalSorter({[]: ()})


def test_constructor_accepts_iterable_predecessors():
    sorter = subject_graphlib.TopologicalSorter({
        "A": [],
        "B": ["A"],
    })

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done("A")
    assert sorter.get_ready() == ("B",)


def test_constructor_accepts_multiple_node_types():
    sorter = subject_graphlib.TopologicalSorter({
        1: (),
        "two": (1,),
        (3, 4): ("two",),
    })

    sorter.prepare()

    assert sorter.get_ready() == (1,)
    sorter.done(1)

    assert sorter.get_ready() == ("two",)
    sorter.done("two")

    assert sorter.get_ready() == ((3, 4),)


def test_none_can_be_used_as_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(None)
    sorter.add("A", None)

    sorter.prepare()

    assert sorter.get_ready() == (None,)
    sorter.done(None)

    assert sorter.get_ready() == ("A",)


def test_integer_nodes():
    sorter = subject_graphlib.TopologicalSorter({
        1: (),
        2: (1,),
        3: (1, 2),
    })

    sorter.prepare()

    assert sorter.get_ready() == (1,)
    sorter.done(1)

    assert sorter.get_ready() == (2,)
    sorter.done(2)

    assert sorter.get_ready() == (3,)


def test_multiple_successors_unblocked_together():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("A",),
        "D": ("A",),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ("B", "C", "D")


def test_successor_requires_all_predecessors():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": (),
        "C": ("A", "B"),
    })

    sorter.prepare()
    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)


def test_successor_unblocked_after_last_predecessor():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("D", "A", "B", "C")
    sorter.add("A")
    sorter.add("B")
    sorter.add("C")

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "C")

    sorter.done("A", "B")
    assert sorter.get_ready() == ()

    sorter.done("C")
    assert sorter.get_ready() == ("D",)


def test_done_without_arguments_is_noop():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.get_ready() == ("A",)

    sorter.done()

    assert sorter.is_active()
    sorter.done("A")

    assert not sorter.is_active()


def test_static_order_can_be_iterated_incrementally():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
    })

    iterator = sorter.static_order()

    assert next(iterator) == "A"
    assert next(iterator) == "B"

    with pytest.raises(StopIteration):
        next(iterator)


def test_static_order_cycle_is_detected_when_iteration_starts():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    iterator = sorter.static_order()

    with pytest.raises(subject_graphlib.CycleError):
        next(iterator)


def test_generic_alias_subscription():
    alias = subject_graphlib.TopologicalSorter[str]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (str,)


def test_generic_alias_with_multiple_types():
    alias = subject_graphlib.TopologicalSorter[tuple[int, str]]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (tuple[int, str],)


def test_repeated_get_ready_and_done_state_transitions():
    sorter = subject_graphlib.TopologicalSorter({
        "A": (),
        "B": ("A",),
        "C": ("B",),
    })

    sorter.prepare()

    assert sorter.is_active()
    assert sorter.get_ready() == ("A",)
    assert sorter.is_active()
    assert sorter.get_ready() == ()

    sorter.done("A")
    assert sorter.is_active()
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert sorter.get_ready() == ("C",)
    assert sorter.is_active()

    sorter.done("C")
    assert not sorter.is_active()
    assert sorter.get_ready() == ()