import pytest
from utils.validators import validate_trip_inputs

@pytest.mark.parametrize("values",[(0,1,1,0),(-1,1,1,0),("abc",1,1,0),(100,0,1,0),(100,1,0,0),(100,1,2,3)])
def test_invalid_trip_inputs(values):
    with pytest.raises(ValueError): validate_trip_inputs(*values)

def test_valid_zero_nights():
    assert validate_trip_inputs(100,1,1,0)==(100.0,1,1,0)
