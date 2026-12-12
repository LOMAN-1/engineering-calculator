
import pytest
import project




def test_addition(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "10+20+30")
    assert project.addition() == 60


def test_addition_decimal(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1.5+2.5")
    assert project.addition() == 4


def test_subtraction(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "20-5-3")
    assert project.subtraction() == 12


def test_multiplication(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2*3*4")
    assert project.multiplication() == 24


def test_multiplication_by_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5*0*10")
    assert project.multiplication() == 0


def test_division(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "100/2/5")
    assert project.division() == 10


def test_division_by_zero(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "10/0")

    assert project.division() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_integer_division(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "20//3//2")
    assert project.integer_division() == 3


def test_integer_division_by_zero(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "10//0")

    assert project.integer_division() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_modulo(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "20%6")
    assert project.modulo() == 2


def test_modulo_by_zero(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "10%0")

    assert project.modulo() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_exponentiation(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "2**3")
    assert project.exponentiation() == 8


def test_exponentiation_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5**0")
    assert project.exponentiation() == 1




def test_square_root(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "25")
    assert project.square_root() == 5


def test_square_root_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.square_root() == 0


def test_square_root_negative(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "-9")

    assert project.square_root() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_factorial(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5")
    assert project.factorial() == 120


def test_factorial_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.factorial() == 1


def test_factorial_negative(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "-5")

    assert project.factorial() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_factorial_decimal(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "5.5")

    assert project.factorial() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_absolute_value_negative(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "-15")
    assert project.absolute_value() == 15


def test_absolute_value_positive(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "15")
    assert project.absolute_value() == 15


def test_absolute_value_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.absolute_value() == 0


def test_percentage_of_number(monkeypatch):
    inputs = iter(["20", "150"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.percentage_of_number() == 30


def test_percentage_zero(monkeypatch):
    inputs = iter(["0", "100"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.percentage_of_number() == 0


def test_rounding(monkeypatch):
    inputs = iter(["12.344", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.rounding() == 12.34


def test_rounding_zero_digits(monkeypatch):
    inputs = iter(["12.7", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.rounding() == 13


def test_rounding_negative_digits(monkeypatch, capsys):
    inputs = iter(["12.5", "-1"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert project.rounding() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


# -------------------------
# Programmer's Tools
# -------------------------

def test_binary_conversion(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "10")
    assert project.binary_conversion() == "1010"


def test_binary_conversion_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.binary_conversion() == "0"


def test_binary_conversion_negative(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "-10")

    assert project.binary_conversion() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_decimal_conversion(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1010")
    assert project.decimal_conversion() == 10


def test_decimal_conversion_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.decimal_conversion() == 0


def test_decimal_conversion_invalid(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "102")

    assert project.decimal_conversion() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_decimal_conversion_empty(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "")

    assert project.decimal_conversion() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_octal_conversion(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "64")
    assert project.octal_conversion() == "100"


def test_octal_conversion_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.octal_conversion() == "0"


def test_octal_conversion_negative(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "-10")

    assert project.octal_conversion() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_hexadecimal_conversion(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "255")
    assert project.hexadecimal_conversion() == "FF"


def test_hexadecimal_conversion_zero(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    assert project.hexadecimal_conversion() == "0"


def test_hexadecimal_conversion_negative(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "-10")

    assert project.hexadecimal_conversion() is None

    captured = capsys.readouterr()
    assert "Error" in captured.out




def test_main_basic_arithmetic(monkeypatch):
    inputs = iter(["1", "1"])
    called = []

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr(project, "addition", lambda: called.append("addition"))

    project.main()

    assert called == ["addition"]


def test_main_programmers_tools(monkeypatch):
    inputs = iter(["2", "1"])
    called = []

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr(
        project,
        "binary_conversion",
        lambda: called.append("binary")
    )

    project.main()

    assert called == ["binary"]


def test_main_invalid_category(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda _: "3")

    project.main()

    captured = capsys.readouterr()
    assert "Invalid operation number" in captured.out


def test_main_invalid_arithmetic_operation(monkeypatch, capsys):
    inputs = iter(["1", "13"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    project.main()

    captured = capsys.readouterr()
    assert "Invalid operation number" in captured.out


def test_main_invalid_programmer_operation(monkeypatch, capsys):
    inputs = iter(["2", "5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    project.main()

    captured = capsys.readouterr()
    assert "Invalid operation number" in captured.out
