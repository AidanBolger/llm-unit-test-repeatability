import pytest

import subject_string


def test_public_constants():
    assert subject_string.whitespace == " \t\n\r\v\f"
    assert subject_string.ascii_lowercase == "abcdefghijklmnopqrstuvwxyz"
    assert subject_string.ascii_uppercase == "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    assert subject_string.ascii_letters == (
        "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    )
    assert subject_string.digits == "0123456789"
    assert subject_string.hexdigits == "0123456789abcdefABCDEF"
    assert subject_string.octdigits == "01234567"
    assert subject_string.punctuation == r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""
    assert subject_string.printable == (
        subject_string.digits
        + subject_string.ascii_letters
        + subject_string.punctuation
        + subject_string.whitespace
    )


def test_public_constants_character_counts():
    assert len(subject_string.whitespace) == 6
    assert len(subject_string.ascii_lowercase) == 26
    assert len(subject_string.ascii_uppercase) == 26
    assert len(subject_string.ascii_letters) == 52
    assert len(subject_string.digits) == 10
    assert len(subject_string.hexdigits) == 22
    assert len(subject_string.octdigits) == 8
    assert len(subject_string.punctuation) == 32
    assert len(subject_string.printable) == 100


def test_public_constants_are_strings():
    for name in subject_string.__all__:
        if name in {"capwords", "Formatter", "Template"}:
            continue
        assert isinstance(getattr(subject_string, name), str)


def test_capwords_basic():
    assert subject_string.capwords("hello world") == "Hello World"
    assert subject_string.capwords("aBc  dEf") == "Abc Def"
    assert subject_string.capwords("HELLO WORLD") == "Hello World"


def test_capwords_whitespace_handling():
    assert subject_string.capwords("  hello\tworld\nagain  ") == (
        "Hello World Again"
    )
    assert subject_string.capwords("") == ""
    assert subject_string.capwords(" \t\n ") == ""


def test_capwords_custom_separator():
    assert subject_string.capwords("hello-world", "-") == "Hello-World"
    assert subject_string.capwords("one::two::three", "::") == (
        "One::Two::Three"
    )
    assert subject_string.capwords("a,,b,", ",") == "A,,B,"
    assert subject_string.capwords("  hello  world  ", " ") == (
        "  Hello  World  "
    )


def test_capwords_none_separator():
    assert subject_string.capwords("one\ttwo\nthree", None) == (
        "One Two Three"
    )


def test_capwords_capitalizes_each_word():
    assert subject_string.capwords("éCOLE straße") == "École Straße"
    assert subject_string.capwords("123abc ABC123") == "123abc Abc123"


def test_template_default_attributes():
    assert subject_string.Template.delimiter == "$"
    assert subject_string.Template.braceidpattern is None
    assert subject_string.Template.flags
    assert subject_string.Template.idpattern == (
        r"(?a:[_a-z][_a-z0-9]*)"
    )


def test_template_named_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="Alice") == "Hello, Alice!"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute(name="Bob") == "Hello, Bob!"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first and ${second}")
    assert template.substitute(first="one", second="two") == "one and two"


def test_template_repeated_identifiers():
    template = subject_string.Template("$name $name ${name}")
    assert template.substitute(name="Alice") == "Alice Alice Alice"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$10")
    assert template.substitute() == "Price: $10"


def test_template_mixed_substitutions_and_escaping():
    template = subject_string.Template("$$$name costs $$${price}")
    assert template.substitute(name="Item", price="20") == (
        "$Item costs $20"
    )


def test_template_substitute_with_mapping():
    template = subject_string.Template("$name is ${age}")
    assert template.substitute({"name": "Alice", "age": 20}) == (
        "Alice is 20"
    )


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name")
    assert template.substitute({"name": "Alice"}, name="Bob") == "Bob"


def test_template_substitute_converts_values_to_strings():
    template = subject_string.Template("$number $flag")
    assert template.substitute(number=42, flag=True) == "42 True"


def test_template_substitute_missing_identifier_raises_key_error():
    template = subject_string.Template("Hello, $name!")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


def test_template_substitute_missing_braced_identifier_raises_key_error():
    template = subject_string.Template("${missing}")
    with pytest.raises(KeyError, match="missing"):
        template.substitute({})


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "$!",
        "$-",
        "${}",
        "${name",
        "${name!}",
        "$9name",
    ],
)
def test_template_invalid_placeholders_raise_value_error(source):
    template = subject_string.Template(source)
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


def test_template_invalid_placeholder_reports_line_and_column():
    template = subject_string.Template("first line\nsecond $!")
    with pytest.raises(
        ValueError,
        match=r"line 2, col 8",
    ):
        template.substitute()


def test_template_invalid_placeholder_at_start():
    template = subject_string.Template("$!")
    with pytest.raises(
        ValueError,
        match=r"line 1, col 1",
    ):
        template.substitute()


def test_template_safe_substitute_missing_identifier():
    template = subject_string.Template("Hello, $name!")
    assert template.safe_substitute() == "Hello, $name!"


def test_template_safe_substitute_missing_braced_identifier():
    template = subject_string.Template("${name}")
    assert template.safe_substitute({}) == "${name}"


def test_template_safe_substitute_existing_identifier():
    template = subject_string.Template("$name")
    assert template.safe_substitute(name="Alice") == "Alice"


def test_template_safe_substitute_invalid_placeholders():
    template = subject_string.Template("Hello $name and $!")
    assert template.safe_substitute(name="Alice") == "Hello Alice and $!"


def test_template_safe_substitute_with_mapping_and_keywords():
    template = subject_string.Template("$first $second")
    assert template.safe_substitute(
        {"first": "one"},
        second="two",
    ) == "one two"


def test_template_is_valid_for_plain_text():
    assert subject_string.Template("plain text").is_valid()


def test_template_is_valid_for_named_placeholders():
    assert subject_string.Template("$name ${value}").is_valid()


def test_template_is_valid_for_escaped_delimiters():
    assert subject_string.Template("$$ and $$$$").is_valid()


@pytest.mark.parametrize(
    "source",
    [
        "$",
        "$!",
        "$9",
        "${}",
        "${name",
    ],
)
def test_template_is_invalid_for_malformed_placeholders(source):
    assert not subject_string.Template(source).is_valid()


def test_template_get_identifiers():
    template = subject_string.Template("$first ${second} $third")
    assert template.get_identifiers() == ["first", "second", "third"]


def test_template_get_identifiers_preserves_first_occurrence_order():
    template = subject_string.Template("$b $a ${b} $c $a")
    assert template.get_identifiers() == ["b", "a", "c"]


def test_template_get_identifiers_with_no_placeholders():
    assert subject_string.Template("plain text $$").get_identifiers() == []


def test_template_get_identifiers_with_invalid_placeholder():
    template = subject_string.Template("valid $name invalid $!")
    assert template.get_identifiers() == ["name"]


def test_template_case_insensitive_identifiers():
    template = subject_string.Template("$NAME ${Value}")
    assert template.substitute(NAME="Alice", Value="Bob") == "Alice Bob"


def test_template_identifier_character_boundaries():
    template = subject_string.Template("$_name ${value_2} $a9")
    assert template.get_identifiers() == ["_name", "value_2", "a9"]


def test_template_rejects_non_ascii_identifier_initial_character():
    template = subject_string.Template("$é")
    assert not template.is_valid()


def test_template_subclass_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("%name %%")
    assert template.substitute(name="Alice") == "Alice %"


def test_template_subclass_custom_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r"[a-z]+"

    template = CustomTemplate("$name ${value}")
    assert template.substitute(name="Alice", value="Bob") == "Alice Bob"


def test_template_subclass_custom_pattern():
    class CustomTemplate(subject_string.Template):
        pattern = r"(?P<escaped>%%)|(?P<named>%[a-z]+)"

    template = CustomTemplate("%name")
    with pytest.raises(ValueError, match="Unrecognized named group"):
        template.substitute(name="Alice")


def test_formatter_basic_positional_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "Alice") == "Hello, Alice!"


def test_formatter_named_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="Bob") == "Hello, Bob!"


def test_formatter_manual_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == (
        "second first"
    )


def test_formatter_automatic_positional_indexing():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {}", "one", "two") == "one two"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:05d}", 42) == "00042"


def test_formatter_conversion_flags():
    formatter = subject_string.Formatter()
    value = "hello"
    assert formatter.format("{!s}", value) == "hello"
    assert formatter.format("{!r}", value) == "'hello'"
    assert formatter.format("{!a}", "café") == "'caf\\xe9'"


def test_formatter_attribute_lookup():
    class Person:
        name = "Alice"

    formatter = subject_string.Formatter()
    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_lookup():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["first", "second"]) == "second"
    assert formatter.format("{data[key]}", data={"key": "value"}) == "value"


def test_formatter_nested_attribute_and_item_lookup():
    class Address:
        city = "Toronto"

    class Person:
        address = Address()

    formatter = subject_string.Formatter()
    assert formatter.format("{0.address.city}", Person()) == "Toronto"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{value:{width}}", value=42, width=5) == "   42"


def test_formatter_literal_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_plain_text():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_get_value_positional():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("first",), {}) == "first"


def test_formatter_get_value_keyword():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_positional_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(1, ("only",), {})


def test_formatter_get_value_missing_keyword_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value("missing", (), {})


def test_formatter_convert_field():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", "s") == "hello"
    assert formatter.convert_field("hello", "r") == "'hello'"
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_unknown_conversion_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("hello", "x")


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(42, "04d") == "0042"
    assert formatter.format_field("hello", ">10") == "     hello"


def test_formatter_parse():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_get_field():
    formatter = subject_string.Formatter()
    obj, used = formatter.get_field("0", ("value",), {})
    assert obj == "value"
    assert used == 0

    obj, used = formatter.get_field("name", (), {"name": "Alice"})
    assert obj == "Alice"
    assert used == "name"


def test_formatter_mixed_manual_and_automatic_numbering_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "one", "two")


def test_formatter_automatic_then_manual_numbering_raises_value_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "one")


def test_formatter_missing_positional_argument_raises_index_error():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises_key_error():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{missing}")


def test_formatter_invalid_format_specification_propagates_error():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{value:invalid}", value=42)


def test_formatter_check_unused_args_default_is_noop():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{0} {name}",
        ("hello",),
        {"name": "world"},
    ) == "hello world"


def test_formatter_vformat_manual_numbering():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{1} {0}",
        ("first", "second"),
        {},
    ) == "second first"


def test_formatter_vformat_automatic_numbering():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{} {}",
        ("first", "second"),
        {},
    ) == "first second"


def test_formatter_vformat_tracks_used_arguments():
    class TrackingFormatter(subject_string.Formatter):
        def __init__(self):
            self.used = None

        def check_unused_args(self, used_args, args, kwargs):
            self.used = set(used_args)

    formatter = TrackingFormatter()
    assert formatter.format("{0} {name}", "value", name="Alice") == (
        "value Alice"
    )
    assert formatter.used == {0, "name"}


def test_formatter_recursive_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}.{2}f}", 3.14159, 8, 2) == "    3.14"


def test_formatter_vformat_recursion_limit():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_format_returns_string():
    formatter = subject_string.Formatter()
    result = formatter.format("value={}", 10)
    assert isinstance(result, str)
    assert result == "value=10"


def test_all_contains_expected_public_names():
    assert subject_string.__all__ == [
        "ascii_letters",
        "ascii_lowercase",
        "ascii_uppercase",
        "capwords",
        "digits",
        "hexdigits",
        "octdigits",
        "printable",
        "punctuation",
        "whitespace",
        "Formatter",
        "Template",
    ]