from getApi import get_github_login

def test_get_github_login():
    result = get_github_login("aluminio36")
    assert result is None
