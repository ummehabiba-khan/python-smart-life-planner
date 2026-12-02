from pathlib import Path
from dataclasses import replace
from utils.data_manager import DataManager
from utils.calculations import money
from services.trip_planner import TripPlanner
from services.trip_optimizer import TripOptimizer
from services.budget_manager import MonthlyBudgetManager
from pdf.pdf_generator import PDFReportGenerator

BASE = Path(__file__).resolve().parent
dm = DataManager(BASE)
planner = TripPlanner(dm)
optimizer = TripOptimizer(planner)
budgets = MonthlyBudgetManager(dm)
pdf = PDFReportGenerator(BASE)

def ask(prompt, default=None):
    value = input(f"{prompt}" + (f" [{default}]" if default is not None else "") + ": ").strip()
    return value if value else default

def trip_menu():
    print("\nDestinations:", ", ".join(d.name for d in planner.destinations.values()))
    try:
        plan = planner.create_plan(float(ask("Available budget (PKR)")), int(ask("Travellers")),
            ask("Destination"), ask("Departure city"), int(ask("Days")), int(ask("Nights")),
            ask("Travel category Budget/Standard/Premium","Standard"),
            ask("Transport preference","Bus"), ask("Accommodation preference","Hotel"))
        while True:
            planner.recalculate(plan)
            print("\n",plan.destination, "|", plan.travellers, "travellers |", plan.days, "days /",plan.nights,"nights")
            for key,value in plan.costs.items(): print(f"{key.replace('_',' ').title()}: {money(value) if isinstance(value,(int,float)) else value}")
            print("Status:",plan.feasibility["status"],"| Shortage:",money(plan.feasibility["shortage"]))
            if plan.feasibility["status"] == "Over Budget":
                print("\nCalculated alternatives:")
                print("Minimum required budget:", money(plan.costs["total"]))
                print("Maximum affordable travellers:", optimizer.max_affordable_travellers(plan))
                shorter = optimizer.shorter_duration(plan)
                print("Feasible shorter duration:", f"{shorter.days} days / {shorter.nights} nights" if shorter else "No duration is affordable")
                choices = optimizer.affordable_destinations(plan)
                print("Affordable destinations:", ", ".join(f"{p.destination} ({money(p.costs['total'])})" for p in choices) or "None")
            print("\n1 Modify  2 Itinerary  3 Confirm & PDF  4 Cancel")
            choice = ask("Select")
            if choice == "1":
                candidate = replace(plan)
                try:
                    print("Leave blank to keep current value.")
                    candidate.budget = float(ask("Budget",plan.budget))
                    candidate.travellers = int(ask("Travellers",plan.travellers))
                    candidate.destination = ask("Destination",plan.destination)
                    candidate.days = int(ask("Days",plan.days)); candidate.nights = int(ask("Nights",plan.nights))
                    candidate.transportation = ask("Transportation",plan.transportation)
                    candidate.accommodation = ask("Accommodation",plan.accommodation)
                    candidate.travel_category = ask("Travel category",plan.travel_category)
                    planner.recalculate(candidate)
                    if ask("Apply this change? (y/n)","n").lower() == "y": plan = candidate
                    else: print("Change cancelled; previous plan preserved.")
                except (ValueError, TypeError) as exc: print("Could not apply changes:",exc)
            elif choice == "2":
                print("\n".join(planner.itinerary(plan)))
            elif choice == "3":
                if plan.feasibility["status"] == "Over Budget":
                    print("Cannot confirm an over-budget trip. Choose an affordable alternative first.")
                    continue
                if ask("Confirm this trip and save? (y/n)","n").lower() == "y":
                    plan.confirmed = True
                    plan.itinerary = planner.itinerary(plan)
                    planner.save_confirmed(plan)
                    path = pdf.trip_pdf(plan, planner.itinerary(plan))
                    print("Trip saved. PDF:",path)
                return
            elif choice == "4": return
            else: print("Invalid option.")

    except (ValueError, TypeError, KeyError) as exc:
        print("Invalid trip details:", exc)
def budget_menu():
    try:
        month = ask("Budget month (e.g. December 2026)")
        kind = ask("Budget type: Home & Kitchen / Personal Finance")
        budget = budgets.create_budget(month,kind,float(ask("Total monthly available amount (PKR)")))
        print("Categories:",", ".join(budget.planned))
        while True:
            print("\n1 Set planned amount  2 Add custom category  3 Record expense  4 View summary  5 Update expense  6 Delete expense  7 Save & PDF  8 Back")
            choice=ask("Select")
            try:
                if choice=="1":
                    cat=ask("Category"); budgets.set_planned(budget,cat,float(ask("Planned amount")))
                elif choice=="2":
                    budgets.add_category(budget,ask("New category"),float(ask("Planned amount","0")))
                elif choice=="3":
                    eid=budgets.add_expense(budget,ask("Category"),float(ask("Amount")),ask("Description"),ask("Date YYYY-MM-DD"))
                    print("Expense ID:",eid)
                elif choice=="4":
                    s=budgets.summary(budget)
                    print("Planned:",money(s["planned_total"]),"Actual:",money(s["actual_total"]),
                          "Balance:",money(s["remaining_balance"]),"Savings:",f"{s['savings_percentage']:.2f}%")
                    print("Overspending:",s["overspending_categories"] or "None")
                    for e in budget.expenses: print(e)
                elif choice=="5":
                    eid=ask("Expense ID"); amount=ask("New amount (blank to keep)")
                    budgets.update_expense(budget,eid,**({"amount":float(amount)} if amount else {}))
                elif choice=="6": budgets.delete_expense(budget,ask("Expense ID"))
                elif choice=="7":
                    budgets.save(budget); path=pdf.budget_pdf(budget,budgets.summary(budget))
                    print("Budget saved. PDF:",path); return
                elif choice=="8": return
                else: print("Invalid option.")
            except (ValueError,KeyError) as exc: print("Error:",exc)
    except (ValueError,TypeError) as exc: print("Could not create budget:",exc)

def previous_reports():
    print("\nSaved trips:",len(dm.load_json("data/trips.json",[])))
    print("Saved monthly budgets:",len(dm.load_json("data/budgets.json",[])))
    report_dir=BASE/"reports"
    for path in sorted(report_dir.glob("*.pdf")): print(path.name)

def main():
    print("Welcome to Smart Life Planner — all destination costs are estimates, not guaranteed market prices.")
    while True:
        print("\nMAIN MENU\n1 Pakistan Trip Planner\n2 Monthly Budget Manager\n3 View Previous Reports\n4 Developer Information\n5 Exit")
        choice=ask("Select")
        if choice=="1": trip_menu()
        elif choice=="2": budget_menu()
        elif choice=="3": previous_reports()
        elif choice=="4":
            print(dm.load_json("config/developer.json",{}))
        elif choice=="5": print("Goodbye!"); break
        else: print("Invalid menu option.")

if __name__=="__main__": main()
