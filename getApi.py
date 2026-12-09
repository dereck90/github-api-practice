import requests

def get_github_login(username):
    
    try:
        response = requests.get(f"https://api.github.com/users/{username}")

        if response.status_code == 200:
            data = response.json()
            return data.get("login")
        else:
            return None
    except requests.exceptions.RequestException as e:
        print(e)
        return None

if __name__ == "__main__":
    
    userid = input("Enter Github username: ")
    login = get_github_login(userid)

    if login is None:
        print("Username not found. Try again")
    else:
        print(login)