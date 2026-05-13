from main import create_event

def test_create_event():
    assert create_event("party") == "party"