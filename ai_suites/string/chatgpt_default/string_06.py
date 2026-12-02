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
    names = [
        "whitespace",
        "ascii_lowercase",
        "ascii_uppercase",
        "ascii_letters",
        "digits",
        "hexdigits",
        "octdigits",
        "punctuation",
        "printable",
    ]
    for name in names:
        assert isinstance(getattr(subject_string, name), str)


def test_all_exports():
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


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("hello world", "Hello World"),
        (" aBc  dEf ", "Abc Def"),
        ("", ""),
        ("hello", "Hello"),
        ("HELLO WORLD", "Hello World"),
        ("one\ttwo\nthree", "One Two Three"),
        ("  multiple   spaces  ", "Multiple Spaces"),
        ("123 ABC", "123 Abc"),
        ("éCOLE café", "École Café"),
    ],
)
def test_capwords_default_separator(value, expected):
    assert subject_string.capwords(value) == expected


def test_capwords_none_separator():
    assert subject_string.capwords("  hello\tworld\npython  ", None) == (
        "Hello World Python"
    )


@pytest.mark.parametrize(
    ("value", "separator", "expected"),
    [
        ("hello_world", "_", "Hello_World"),
        ("one--two--three", "--", "One--Two--Three"),
        ("a,b,c", ",", "A,B,C"),
        ("hello world", " ", "Hello World"),
        ("", ",", ""),
        ("one", ",", "One"),
        ("a,,b", ",", "A,,B"),
        ("_hello__world_", "_", "_Hello__World_"),
    ],
)
def test_capwords_explicit_separator(value, separator, expected):
    assert subject_string.capwords(value, separator) == expected


def test_capwords_empty_separator_uses_default():
    assert subject_string.capwords("hello world", "") == "Hello World"


def test_capwords_non_string_input_raises():
    with pytest.raises(AttributeError):
        subject_string.capwords(123)


def test_template_basic_substitution():
    template = subject_string.Template("Hello, $name!")
    assert template.substitute(name="World") == "Hello, World"


def test_template_braced_substitution():
    template = subject_string.Template("Hello, ${name}!")
    assert template.substitute({"name": "World"}) == "Hello, World"


def test_template_multiple_substitutions():
    template = subject_string.Template("$first $second $first")
    assert template.substitute(first="one", second="two") == "one two one"


def test_template_escaped_delimiter():
    template = subject_string.Template("Price: $$10")
    assert template.substitute() == "Price: $10"


def test_template_empty_string():
    template = subject_string.Template("")
    assert template.substitute() == ""
    assert template.safe_substitute() == ""
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_without_placeholders():
    template = subject_string.Template("plain text")
    assert template.substitute() == "plain text"
    assert template.safe_substitute() == "plain text"
    assert template.is_valid()
    assert template.get_identifiers() == []


def test_template_mapping_argument():
    template = subject_string.Template("$name is $age")
    assert template.substitute({"name": "Alice", "age": 20}) == "Alice is 20"


def test_template_keyword_arguments_override_mapping():
    template = subject_string.Template("$name $age")
    assert template.substitute(
        {"name": "Alice", "age": 20},
        name="Bob",
    ) == "Bob 20"


def test_template_mapping_values_are_converted_to_strings():
    template = subject_string.Template("$number $value")
    assert template.substitute(number=42, value=None) == "42 None"


def test_template_case_insensitive_identifiers():
    template = subject_string.Template("$NAME ${Name}")
    assert template.substitute(NAME="Alice", Name="Bob") == "Alice Bob"


@pytest.mark.parametrize(
    "identifier",
    ["name", "_name", "name1", "_1", "a_b", "abc123"],
)
def test_template_valid_identifiers(identifier):
    template = subject_string.Template("$" + identifier)
    assert template.is_valid()
    assert template.get_identifiers() == [identifier]


@pytest.mark.parametrize(
    "identifier",
    ["", "1name", "name-value", "name.value", "name value"],
)
def test_template_invalid_identifiers(identifier):
    template = subject_string.Template("${" + identifier + "}")
    assert not template.is_valid()
    with pytest.raises(ValueError):
        template.substitute()


def test_template_unicode_identifier_is_invalid():
    template = subject_string.Template("$éclair")
    assert not template.is_valid()
    with pytest.raises(ValueError):
        template.substitute()


def test_template_substitute_missing_identifier_raises_keyerror():
    template = subject_string.Template("Hello $name")
    with pytest.raises(KeyError, match="name"):
        template.substitute()


def test_template_safe_substitute_missing_identifier():
    template = subject_string.Template("Hello $name")
    assert template.safe_substitute() == "Hello $name"


def test_template_safe_substitute_preserves_invalid_placeholder():
    template = subject_string.Template("Hello $")
    assert template.safe_substitute() == "Hello $"


def test_template_safe_substitute_replaces_available_identifiers():
    template = subject_string.Template("$first $missing $second")
    assert template.safe_substitute(first="A", second="B") == (
        "A $missing B"
    )


def test_template_safe_substitute_mapping_and_keywords():
    template = subject_string.Template("$first $second")
    assert template.safe_substitute(
        {"first": "A"},
        second="B",
    ) == "A B"


def test_template_substitute_bare_delimiter_raises_valueerror():
    template = subject_string.Template("Hello $")
    with pytest.raises(ValueError, match="Invalid placeholder"):
        template.substitute()


def test_template_substitute_invalid_placeholder_position():
    template = subject_string.Template("Hello\nworld $")
    with pytest.raises(ValueError, match=r"line 2, col 7"):
        template.substitute()


def test_template_invalid_placeholder_at_first_character():
    template = subject_string.Template("$")
    with pytest.raises(ValueError, match=r"line 1, col 1"):
        template.substitute()


def test_template_invalid_placeholder_after_newline():
    template = subject_string.Template("first\n$")
    with pytest.raises(ValueError, match=r"line 2, col 1"):
        template.substitute()


def test_template_is_valid_with_escaped_delimiters():
    template = subject_string.Template("$$ and $$$$")
    assert template.is_valid()
    assert template.get_identifiers() == []
    assert template.substitute() == "$ and $$"


def test_template_get_identifiers_preserves_order_and_uniqueness():
    template = subject_string.Template("$first ${second} $first $third ${second}")
    assert template.get_identifiers() == ["first", "second", "third"]


def test_template_get_identifiers_with_invalid_placeholder():
    template = subject_string.Template("$valid $")
    assert template.get_identifiers() == ["valid"]


def test_template_get_identifiers_with_only_escaped_delimiters():
    template = subject_string.Template("$$$$")
    assert template.get_identifiers() == []


def test_template_stores_original_template():
    source = "Hello $name"
    template = subject_string.Template(source)
    assert template.template == source


def test_template_default_attributes():
    assert subject_string.Template.delimiter == "$"
    assert subject_string.Template.idpattern == (
        r"(?a:[_a-z][_a-z0-9]*)"
    )
    assert subject_string.Template.braceidpattern is None


def test_template_custom_delimiter():
    class PercentTemplate(subject_string.Template):
        delimiter = "%"

    template = PercentTemplate("%name %%")
    assert template.substitute(name="Alice") == "Alice %"
    assert template.is_valid()
    assert template.get_identifiers() == ["name"]


def test_template_custom_identifier_pattern():
    class NumericTemplate(subject_string.Template):
        idpattern = r"[a-z]+[0-9]+"

    template = NumericTemplate("$item123")
    assert template.is_valid()
    assert template.substitute(item123="value") == "value"


def test_template_custom_braced_identifier_pattern():
    class CustomTemplate(subject_string.Template):
        idpattern = r"[a-z]+"
        braceidpattern = r"[0-9]+"

    template = CustomTemplate("$name ${123}")
    assert template.is_valid()
    assert template.substitute(name="Alice", **{"123": "value"}) == (
        "Alice value"
    )


def test_template_custom_pattern():
    class CustomPatternTemplate(subject_string.Template):
        pattern = r"""
        (?P<escaped>%%) |
        %(?P<named>[a-z]+) |
        (?P<braced>) |
        (?P<invalid>)
        """

    template = CustomPatternTemplate("%name")
    assert template.substitute(name="Alice") == "Alice"


def test_formatter_basic_formatting():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {}!", "World") == "Hello, World!"


def test_formatter_named_arguments():
    formatter = subject_string.Formatter()
    assert formatter.format("Hello, {name}!", name="Alice") == (
        "Hello, Alice!"
    )


def test_formatter_manual_positional_arguments():
    formatter = subject_string.Formatter()
    assert formatter.format("{1} {0}", "first", "second") == (
        "second first"
    )


def test_formatter_automatic_positional_numbering():
    formatter = subject_string.Formatter()
    assert formatter.format("{} {} {}", "a", "b", "c") == "a b c"


def test_formatter_repeated_arguments():
    formatter = subject_string.Formatter()
    assert formatter.format("{0} {0}", "value") == "value value"


def test_formatter_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{:.2f}", 3.14159) == "3.14"
    assert formatter.format("{:04d}", 7) == "0007"


def test_formatter_conversion_s():
    formatter = subject_string.Formatter()
    assert formatter.format("{!s}", 123) == "123"


def test_formatter_conversion_r():
    formatter = subject_string.Formatter()
    assert formatter.format("{!r}", "hello") == "'hello'"


def test_formatter_conversion_a():
    formatter = subject_string.Formatter()
    assert formatter.format("{!a}", "café") == "'caf\\xe9'"


def test_formatter_unknown_conversion_raises_valueerror():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.format("{!q}", "hello")


def test_formatter_attribute_access():
    formatter = subject_string.Formatter()

    class Person:
        name = "Alice"

    assert formatter.format("{0.name}", Person()) == "Alice"


def test_formatter_item_access():
    formatter = subject_string.Formatter()
    assert formatter.format("{0[1]}", ["first", "second"]) == "second"


def test_formatter_nested_attribute_and_item_access():
    formatter = subject_string.Formatter()
    data = {"people": [{"name": "Alice"}, {"name": "Bob"}]}
    assert formatter.format("{0[people][1][name]}", data) == "Bob"


def test_formatter_nested_format_specification():
    formatter = subject_string.Formatter()
    assert formatter.format("{0:{1}}", 12, "04d") == "0012"


def test_formatter_escaped_braces():
    formatter = subject_string.Formatter()
    assert formatter.format("{{hello}}") == "{hello}"


def test_formatter_empty_format_string():
    formatter = subject_string.Formatter()
    assert formatter.format("") == ""


def test_formatter_literal_text():
    formatter = subject_string.Formatter()
    assert formatter.format("plain text") == "plain text"


def test_formatter_vformat():
    formatter = subject_string.Formatter()
    assert formatter.vformat(
        "{name}: {0}",
        ("value",),
        {"name": "key"},
    ) == "key: value"


def test_formatter_parse():
    formatter = subject_string.Formatter()
    parsed = list(formatter.parse("Hello {name}!"))
    assert parsed == [
        ("Hello ", "name", "", None),
        ("!", None, None, None),
    ]


def test_formatter_get_value_positional():
    formatter = subject_string.Formatter()
    assert formatter.get_value(0, ("value",), {}) == "value"


def test_formatter_get_value_keyword():
    formatter = subject_string.Formatter()
    assert formatter.get_value("name", (), {"name": "Alice"}) == "Alice"


def test_formatter_get_value_missing_positional_raises_indexerror():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.get_value(0, (), {})


def test_formatter_get_value_missing_keyword_raises_keyerror():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.get_value("missing", (), {})


def test_formatter_get_field():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field("0", ("value",), {})
    assert value == "value"
    assert used == 0


def test_formatter_get_field_item_access():
    formatter = subject_string.Formatter()
    value, used = formatter.get_field("0[1]", (["a", "b"],), {})
    assert value == "b"
    assert used == 0


def test_formatter_format_field():
    formatter = subject_string.Formatter()
    assert formatter.format_field(12, "04d") == "0012"
    assert formatter.format_field("hello", "") == "hello"


def test_formatter_convert_field_without_conversion():
    formatter = subject_string.Formatter()
    value = object()
    assert formatter.convert_field(value, None) is value


def test_formatter_convert_field_string():
    formatter = subject_string.Formatter()
    assert formatter.convert_field(42, "s") == "42"


def test_formatter_convert_field_repr():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("hello", "r") == "'hello'"


def test_formatter_convert_field_ascii():
    formatter = subject_string.Formatter()
    assert formatter.convert_field("café", "a") == "'caf\\xe9'"


def test_formatter_convert_field_invalid_conversion():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Unknown conversion specifier"):
        formatter.convert_field("value", "x")


def test_formatter_mixed_manual_and_automatic_numbering_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{0} {}", "a", "b")


def test_formatter_mixed_automatic_and_manual_numbering_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="cannot switch"):
        formatter.format("{} {0}", "a")


def test_formatter_missing_positional_argument_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(IndexError):
        formatter.format("{}")


def test_formatter_missing_keyword_argument_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(KeyError):
        formatter.format("{missing}")


def test_formatter_invalid_format_spec_raises():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError):
        formatter.format("{0:invalid}", 10)


def test_formatter_custom_check_unused_args():
    class StrictFormatter(subject_string.Formatter):
        def check_unused_args(self, used_args, args, kwargs):
            unused = set(range(len(args))) - used_args
            unused.update(set(kwargs) - used_args)
            if unused:
                raise ValueError("Unused arguments")

    formatter = StrictFormatter()
    assert formatter.format("{0}", "used") == "used"

    with pytest.raises(ValueError, match="Unused arguments"):
        formatter.format("{0}", "used", "unused")


def test_formatter_custom_format_field():
    class BracketFormatter(subject_string.Formatter):
        def format_field(self, value, format_spec):
            return "[" + format(value, format_spec) + "]"

    formatter = BracketFormatter()
    assert formatter.format("Value: {0}", 42) == "Value: [42]"


def test_formatter_custom_get_value():
    class DefaultFormatter(subject_string.Formatter):
        def get_value(self, key, args, kwargs):
            try:
                return super().get_value(key, args, kwargs)
            except KeyError:
                return "default"

    formatter = DefaultFormatter()
    assert formatter.format("{missing}", ) == "default"


def test_formatter_custom_convert_field():
    class UpperFormatter(subject_string.Formatter):
        def convert_field(self, value, conversion):
            if conversion == "u":
                return str(value).upper()
            return super().convert_field(value, conversion)

    formatter = UpperFormatter()
    assert formatter.format("{0!u}", "hello") == "HELLO"


def test_formatter_recursion_depth_boundary():
    formatter = subject_string.Formatter()
    with pytest.raises(ValueError, match="Max string recursion exceeded"):
        formatter._vformat("", (), {}, set(), -1)


def test_formatter_check_unused_args_default_does_nothing():
    formatter = subject_string.Formatter()
    assert formatter.check_unused_args(set(), (), {}) is None