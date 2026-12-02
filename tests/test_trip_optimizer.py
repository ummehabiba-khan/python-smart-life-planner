def test_optimizer_only_returns_affordable(planner):
    from services.trip_optimizer import TripOptimizer
    p=planner.create_plan(100000,2,"Murree","Lahore",2,1)
    p.budget=50000; planner.recalculate(p)
    options=TripOptimizer(planner).affordable_destinations(p)
    assert all(x.costs["total"] <= p.budget for x in options)
def test_max_affordable_travellers(planner):
    from services.trip_optimizer import TripOptimizer
    p=planner.create_plan(30000,2,"Lahore","Sahiwal",1,0)
    n=TripOptimizer(planner).max_affordable_travellers(p)
    assert 0 <= n <= 100
