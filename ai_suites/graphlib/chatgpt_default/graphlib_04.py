import pytest

import subject_graphlib


def test_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False
    assert bool(sorter) is False


def test_empty_graph_from_empty_mapping():
    sorter = subject_graphlib.TopologicalSorter({})
    sorter.prepare()

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_single_node_without_predecessors():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    sorter.prepare()

    assert sorter.is_active() is True
    assert sorter.get_ready() == ("A",)
    assert sorter.is_active() is True
    sorter.done("A")
    assert sorter.is_active() is False
    assert sorter.get_ready() == ()


def test_linear_graph_static_order():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "C": ["B"],
            "B": ["A"],
            "A": [],
        }
    )

    assert list(sorter.static_order()) == ["A", "B", "C"]


def test_linear_graph_incremental_order():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("C", "B")
    sorter.add("B", "A")
    sorter.add("A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.is_active() is True

    sorter.done("A")
    assert sorter.get_ready() == ("B",)

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_multiple_independent_nodes_are_ready_together():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")
    sorter.add("C")

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "C")
    sorter.done("A", "B", "C")
    assert sorter.is_active() is False


def test_multiple_predecessors_unlock_node_only_after_all_are_done():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "C": ["A", "B"],
            "A": [],
            "B": [],
        }
    )

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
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
    sorter.add("C", "A")
    sorter.add("C", "B")

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B")

    sorter.done("A")
    assert sorter.get_ready() == ()

    sorter.done("B")
    assert sorter.get_ready() == ("C",)

    sorter.done("C")
    assert sorter.is_active() is False


def test_duplicate_predecessor_is_counted_twice():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A", "A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done("A")

    assert sorter.get_ready() == ("B",)
    sorter.done("B")

    assert sorter.is_active() is False


def test_duplicate_predecessor_across_repeated_add_calls():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("B", "A")
    sorter.add("B", "A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done("A")

    assert sorter.get_ready() == ("B",)
    sorter.done("B")

    assert sorter.is_active() is False


def test_graph_constructor_adds_all_nodes_and_dependencies():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "C": ["A", "B"],
            "A": [],
            "B": [],
            "D": [],
        }
    )

    sorter.prepare()

    assert sorter.get_ready() == ("A", "B", "D")
    sorter.done("A", "B", "D")

    assert sorter.get_ready() == ("C",)
    sorter.done("C")

    assert sorter.is_active() is False


def test_bool_matches_is_active():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(1)
    sorter.prepare()

    assert bool(sorter) is True
    assert sorter.is_active() is True

    assert sorter.get_ready() == (1,)
    assert bool(sorter) is True

    sorter.done(1)

    assert bool(sorter) is False
    assert sorter.is_active() is False


def test_is_active_while_ready_nodes_have_not_been_returned():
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


def test_get_ready_returns_tuple():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    result = sorter.get_ready()

    assert isinstance(result, tuple)
    assert result == ("A",)


def test_get_ready_can_be_called_repeatedly():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.get_ready() == ()

    sorter.done("A")
    assert sorter.get_ready() == ()


def test_done_accepts_multiple_nodes():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "C": ["A", "B"],
            "A": [],
            "B": [],
        }
    )

    sorter.prepare()
    assert sorter.get_ready() == ("A", "B")

    sorter.done("A", "B")

    assert sorter.get_ready() == ("C",)
    sorter.done("C")

    assert sorter.is_active() is False


def test_done_unlocks_multiple_successors():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "B": ["A"],
            "C": ["A"],
            "A": [],
        }
    )

    sorter.prepare()
    assert sorter.get_ready() == ("A",)

    sorter.done("A")

    assert sorter.get_ready() == ("B", "C")

    sorter.done("B", "C")
    assert sorter.is_active() is False


def test_add_after_prepare_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.prepare()

    with pytest.raises(ValueError, match="Nodes cannot be added after a call to prepare"):
        sorter.add("A")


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
    sorter.add("A")

    with pytest.raises(ValueError, match=r"prepare\(\) must be called first"):
        sorter.done("A")


def test_done_unknown_node_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("unknown")


def test_done_node_that_is_not_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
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


def test_done_node_not_yet_returned_by_get_ready_raises_value_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.prepare()

    with pytest.raises(ValueError, match="node 'A' was not passed out"):
        sorter.done("A")


def test_done_one_valid_then_invalid_node_preserves_first_completion():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B")

    sorter.prepare()
    sorter.get_ready()

    with pytest.raises(ValueError, match="node 'unknown' was not added using add"):
        sorter.done("A", "unknown")

    assert sorter._node2info["A"].npredecessors == -2
    assert sorter._nfinished == 1


def test_cycle_error_is_value_error_subclass():
    assert issubclass(subject_graphlib.CycleError, ValueError)


def test_self_cycle_raises_cycle_error_with_cycle_path():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "A")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    assert exc_info.value.args[0] == "nodes are in a cycle"
    assert exc_info.value.args[1] == ["A", "A"]


def test_two_node_cycle_reports_closed_cycle():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) == 3
    assert set(cycle[:-1]) == {"A", "B"}
    assert all(
        cycle[i + 1] in sorter._node2info[cycle[i]].successors
        for i in range(len(cycle) - 1)
    )


def test_cycle_error_contains_valid_predecessor_edges():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "A": ["C"],
            "B": ["A"],
            "C": ["B"],
        }
    )

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) == 4

    for current, following in zip(cycle, cycle[1:]):
        assert following in sorter._node2info[current].successors


def test_cycle_error_allows_processing_independent_nodes():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "A": [],
            "B": ["C"],
            "C": ["B"],
        }
    )

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)
    assert sorter.is_active() is True

    sorter.done("A")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_cycle_error_allows_processing_unblocked_nodes():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "A": [],
            "B": ["A"],
            "C": ["C"],
        }
    )

    with pytest.raises(subject_graphlib.CycleError):
        sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done("A")

    assert sorter.get_ready() == ("B",)
    sorter.done("B")

    assert sorter.get_ready() == ()
    assert sorter.is_active() is False


def test_static_order_returns_generator():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    result = sorter.static_order()

    assert iter(result) is result
    assert next(result) == "A"

    with pytest.raises(StopIteration):
        next(result)


def test_static_order_does_not_require_manual_prepare_or_done():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "C": ["A", "B"],
            "A": [],
            "B": [],
        }
    )

    order = list(sorter.static_order())

    assert order[0] in {"A", "B"}
    assert order[1] in {"A", "B"}
    assert order[0] != order[1]
    assert order[2] == "C"


def test_static_order_cycle_raises_cycle_error():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A", "B")
    sorter.add("B", "A")

    with pytest.raises(subject_graphlib.CycleError):
        list(sorter.static_order())


def test_static_order_empty_graph():
    sorter = subject_graphlib.TopologicalSorter()

    assert list(sorter.static_order()) == []


def test_static_order_single_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("only")

    assert list(sorter.static_order()) == ["only"]


def test_static_order_with_duplicate_dependencies():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("B", "A", "A")

    assert list(sorter.static_order()) == ["A", "B"]


def test_nodes_can_be_non_string_hashable_objects():
    node_a = 1
    node_b = (2, 3)
    node_c = frozenset({4, 5})

    sorter = subject_graphlib.TopologicalSorter()
    sorter.add(node_c, node_b)
    sorter.add(node_b, node_a)
    sorter.add(node_a)

    sorter.prepare()

    assert sorter.get_ready() == (node_a,)
    sorter.done(node_a)

    assert sorter.get_ready() == (node_b,)
    sorter.done(node_b)

    assert sorter.get_ready() == (node_c,)
    sorter.done(node_c)

    assert sorter.is_active() is False


def test_unhashable_node_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add([])


def test_unhashable_predecessor_raises_type_error():
    sorter = subject_graphlib.TopologicalSorter()

    with pytest.raises(TypeError):
        sorter.add("A", [])


def test_constructor_with_unhashable_node_raises_type_error():
    with pytest.raises(TypeError):
        subject_graphlib.TopologicalSorter({[]: []})


def test_constructor_with_unhashable_predecessor_raises_type_error():
    with pytest.raises(TypeError):
        subject_graphlib.TopologicalSorter({"A": [[]]})


def test_generic_alias_subscription():
    alias = subject_graphlib.TopologicalSorter[int]

    assert alias.__origin__ is subject_graphlib.TopologicalSorter
    assert alias.__args__ == (int,)


def test_cycle_error_can_be_instantiated_directly():
    error = subject_graphlib.CycleError("example", ["A", "B", "A"])

    assert isinstance(error, ValueError)
    assert error.args == ("example", ["A", "B", "A"])


def test_multiple_cycles_report_one_valid_cycle():
    sorter = subject_graphlib.TopologicalSorter(
        {
            "A": ["B"],
            "B": ["A"],
            "C": ["D"],
            "D": ["C"],
        }
    )

    with pytest.raises(subject_graphlib.CycleError) as exc_info:
        sorter.prepare()

    cycle = exc_info.value.args[1]

    assert cycle[0] == cycle[-1]
    assert len(cycle) >= 3

    for current, following in zip(cycle, cycle[1:]):
        assert following in sorter._node2info[current].successors


def test_add_same_node_without_predecessors_does_not_duplicate_node():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")
    sorter.add("A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done("A")
    assert sorter.is_active() is False


def test_done_with_no_arguments_does_nothing():
    sorter = subject_graphlib.TopologicalSorter()
    sorter.add("A")

    sorter.prepare()

    assert sorter.get_ready() == ("A",)
    sorter.done()

    assert sorter.is_active() is True
    sorter.done("A")
    assert sorter.is_active() is False