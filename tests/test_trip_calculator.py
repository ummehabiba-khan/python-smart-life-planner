import pytest

@pytest.mark.parametrize("travellers,days,nights",[(1,1,0),(4,3,2),(5,2,2)])
def test_trip_costs_are_nonnegative(planner,travellers,days,nights):
    p=planner.create_plan(1000000,travellers,"Murree","Lahore",days,nights)
    assert p.costs["total"] >= 0
    assert p.costs["transportation"] > 0
    assert p.costs["accommodation"] >= 0

def test_zero_nights_has_zero_accommodation(planner):
    p=planner.create_plan(100000,2,"Lahore","Sahiwal",1,0)
    assert p.costs["accommodation"] == 0

def test_multiple_rooms(planner):
    p=planner.create_plan(1000000,5,"Murree","Lahore",2,1)
    assert p.costs["rooms"] == 2
