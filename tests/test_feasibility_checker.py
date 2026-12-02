from services.feasibility_checker import TripFeasibilityChecker

def test_exact_budget():
    assert TripFeasibilityChecker().check(100,100)["status"]=="Exactly Within Budget"
def test_one_rupee_short():
    assert TripFeasibilityChecker().check(101,100)["shortage"]==1
def test_one_rupee_surplus():
    assert TripFeasibilityChecker().check(99,100)["balance"]==1
