def test_save_and_load(base):
    from utils.data_manager import DataManager
    dm=DataManager(base); dm.save_json("data/example.json",{"ok":True})
    assert dm.load_json("data/example.json",{})=={"ok":True}
def test_corrupt_json_returns_default(base):
    from utils.data_manager import DataManager
    (base/"data"/"broken.json").write_text("{bad")
    assert DataManager(base).load_json("data/broken.json",[])==[]
