import pytest

def test_unknown_destination(planner):
    with pytest.raises(ValueError): planner.create_plan(10000,1,"Atlantis","Lahore",1,0)
def test_trip_recalculates_after_change(planner):
    p=planner.create_plan(100000,2,"Murree","Lahore",2,1)
    old=p.costs["total"]; p.travellers=3; planner.recalculate(p)
    assert p.costs["total"] != old
def test_confirmation_required_for_save(planner):
    p=planner.create_plan(100000,2,"Murree","Lahore",2,1)
    with pytest.raises(ValueError): planner.save_confirmed(p)
