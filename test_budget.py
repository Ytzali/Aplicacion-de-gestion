"""
Módulo de pruebas unitarias para budget usando pytest.
"""

import pytest
from budget import Category, create_spend_chart

@pytest.fixture
def food_category():
    """Proporciona una categoría de Food pre-inicializada."""
    cat = Category("Food")
    cat.deposit(1000, "initial deposit")
    cat.withdraw(105.55, "groceries")
    return cat

def test_category_initialization(food_category):
    """Valida la correcta inicialización del nombre y el libro contable."""
    assert food_category.name == "Food"
    assert len(food_category.ledger) == 2

def test_deposit_and_balance(food_category):
    """Verifica el funcionamiento de los depósitos y el cálculo del saldo actual."""
    food_category.deposit(50, "bonus")
    assert food_category.get_balance() == 1000 - 105.55 + 50

def test_withdraw_and_check_funds(food_category):
    """Prueba retiros exitosos, infructuosos por saldo insuficiente y el método check_funds."""
    assert food_category.check_funds(2000) is False
    assert food_category.withdraw(2000, "too much") is False
    assert food_category.withdraw(100, "dinner") is True
    assert food_category.check_funds(500) is True

def test_transfer_funds():
    """Valida transferencias entre categorías y la correcta afectación de ambos libros contables."""
    food = Category("Food")
    food.deposit(500, "deposit")
    clothing = Category("Clothing")
    
    success = food.transfer(100, clothing)
    assert success is True
    assert food.get_balance() == 400
    assert clothing.get_balance() == 100
    assert clothing.ledger[0]["description"] == "Transfer from Food"
    assert food.ledger[1]["description"] == "Transfer to Clothing"

def test_category_string_representation():
    """Valida el formato de salida __str__ de la categoría (título, cortes de descripción y alineación)."""
    food = Category("Food")
    food.deposit(900, "deposit")
    food.withdraw(45.75, "milk")
    
    output = str(food)
    lines = output.split("\n")
    assert lines[0] == "*************Food*************"
    assert "deposit" in lines[1]
    assert "900.00" in lines[1]
    assert lines[-1] == "Total: 854.25"

@pytest.mark.parametrize("withdrawals, expected_chart_snippet", [
    ([("Food", 50), ("Clothing", 50)], " 50| o  o "),  # Ambas gastan 50% (llegan hasta el 50%)
    ([("Food", 100), ("Clothing", 0)], "100| o   "),   # Food gasta el 100%
])
def test_spend_chart_generation(withdrawals, expected_chart_snippet):
    """Evalúa la generación del gráfico de gastos para distintas combinaciones mediante parametrización."""
    cats = []
    for name, amt in withdrawals:
        c = Category(name)
        c.deposit(200)
        if amt > 0:
            c.withdraw(amt)
        cats.append(c)
        
    chart = create_spend_chart(cats)
    assert "Percentage spent by category" in chart
    assert expected_chart_snippet in chart