from main import login


def test_success_login():
    assert login("admin", "1234") == "success"


def test_wrong_password():
    assert login("admin", "1111") == "wrong password"


def test_user_not_found():
    assert login("alex", "1234") == "user not found"