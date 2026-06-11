import pytest
from pos_logic import InvalidQuantityError

from main import calculate_total, check_the_quantity

def test_calculate_total():
    test = [
        {"id": "De01", "name": "Demon", "quantity": 2, "unit_price": 10},
        {"id": "G02", "name": "Gan", "quantity": 3, "unit_price": 20},
        {"id": "T03", "name": "Thận", "quantity": 4, "unit_price": 30},
    ] 
    assert calculate_total(test) == 200
    
def test_invalid_quantity():
    with pytest.raises(InvalidQuantityError):
        check_the_quantity(-10)
    with pytest.raises(InvalidQuantityError) as In_exc:
        check_the_quantity(-10)
    assert "Quantity is Negitive" in str(In_exc)

