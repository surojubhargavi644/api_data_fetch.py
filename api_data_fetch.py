import requests

def fetch_user_data():
    """Fetch random user data from public API"""

    url = "https://randomuser.me/api/"

    try:
        # Send GET request
        response = requests.get(url, timeout=10)

        # Check response status
        if response.status_code == 200:
            data = response.json()

            # Extract required fields from nested JSON
            user = data["results"][0]
            first_name = user["name"]["first"]
            last_name = user["name"]["last"]
            email = user["email"]
            country = user["location"]["country"]

            # Display clean output
            print("\nUser Details")
            print("-" * 30)
            print(f"Name    : {first_name} {last_name}")
            print(f"Email   : {email}")
            print(f"Country : {country}")

        else:
            print("Failed to fetch data.")
            print("Status Code:", response.status_code)

    except requests.exceptions.RequestException as error:
        print("API Error occurred:")
        print(error)


# Run the function
if __name__ == "__main__":
    fetch_user_data()

