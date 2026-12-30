import requests
# from pprint import pprint

response = requests.get(
    'https://next-test.condor.com/api/localization/marketNames',
    timeout=10
    )

print("Response Status Code:", response.status_code)
print(response.json())  # Print the JSON response

# if response.status_code == 200:
#     data = response.json()
#     print("Market Names:", data)