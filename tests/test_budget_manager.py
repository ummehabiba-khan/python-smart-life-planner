import pytest

def test_budget_and_expenses(manager):
    b=manager.create_budget("December 2026","Home & Kitchen",100000)
    manager.set_planned(b,"Grocery",20000)
    eid=manager.add_expense(b,"Grocery",5000,"Monthly groceries","2026-12-01")
    s=manager.summary(b)
    assert s["actual_total"]==5000
    assert s["remaining_balance"]==95000
    manager.update_expense(b,eid,amount=6000)
    assert manager.summary(b)["actual_total"]==6000
    manager.delete_expense(b,eid)
    assert manager.summary(b)["actual_total"]==0

def test_duplicate_category(manager):
    b=manager.create_budget("Dec","Personal Finance",50000)
    with pytest.raises(ValueError): manager.add_category(b,"Shopping",100)
def test_overspending(manager):
    b=manager.create_budget("Dec","Personal Finance",1000)
    manager.add_expense(b,"Shopping",1200,"Shoes","2026-12-01")
    s=manager.summary(b)
    assert s["overall_overspending"] is True
    assert "Shopping" in s["overspending_categories"]
def test_nonexistent_expense(manager):
    b=manager.create_budget("Dec","Home & Kitchen",1000)
    with pytest.raises(ValueError): manager.delete_expense(b,"missing")
