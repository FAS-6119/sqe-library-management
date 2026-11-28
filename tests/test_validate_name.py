import pytest

from gradebook.gradebook import MAX_NAME_LENGTH, validate_name

# Equivalence classes for validate_name(name), rule: non-empty string,
# <= 50 chars, letters/spaces/hyphens only (REQ-2)
VALID = [
    "Ali",
    "Ali Khan",
    "Mary-Jane Watson",
    "Jean Claude",
    "A",  # 1-char boundary (see Lab 6)
    "A" * MAX_NAME_LENGTH,  # 50-char boundary (see Lab 6)
]


@pytest.mark.parametrize("name", VALID)
def test_validate_name_valid_classes(name):
    assert validate_name(name) == name


@pytest.mark.parametrize("name", ["", "   "])
def test_validate_name_empty_or_blank(name):
    with pytest.raises(ValueError):
        validate_name(name)


def test_validate_name_over_length():
    with pytest.raises(ValueError):
        validate_name("A" * (MAX_NAME_LENGTH + 1))  # 51 chars


@pytest.mark.parametrize("name", ["Ali123", "Ali@Khan", "Ali_Khan", "-Ali", "Ali#"])
def test_validate_name_digits_or_symbols(name):
    with pytest.raises(ValueError):
        validate_name(name)


@pytest.mark.parametrize("bad", [None, 123, ["Ali"]])
def test_validate_name_non_string(bad):
    with pytest.raises(TypeError):
        validate_name(bad)


# --- Boundary Value Analysis: name length rule (Lab 6, Task 4) ---
@pytest.mark.parametrize(
    "length,expect_ok",
    [
        (0, False),
        (1, True),
        (49, True),
        (50, True),
        (51, False),
    ],
    ids=["zero", "one", "forty-nine", "fifty", "fifty-one"],
)
def test_validate_name_length_boundaries(length, expect_ok):
    name = "A" * length
    if expect_ok:
        assert validate_name(name) == name
    else:
        with pytest.raises(ValueError):
            validate_name(name)
