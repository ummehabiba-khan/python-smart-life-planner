import pytest
from pathlib import Path
from utils.data_manager import DataManager
from services.trip_planner import TripPlanner
from services.budget_manager import MonthlyBudgetManager

@pytest.fixture
def base(tmp_path):
    import shutil
    source = Path(__file__).resolve().parents[1]
    shutil.copytree(source/"data", tmp_path/"data")
    (tmp_path/"config").mkdir()
    (tmp_path/"config"/"developer.json").write_text('{"developer_name":"Test Dev","github_username":"testuser","email":"test@example.com"}')
    return tmp_path

@pytest.fixture
def planner(base):
    return TripPlanner(DataManager(base))

@pytest.fixture
def manager(base):
    return MonthlyBudgetManager(DataManager(base))
