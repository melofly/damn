from os import access

import requests
from faker import Faker

AUTH_URL = "http://127.0.0.1:8000"
UNIVERSITY_URL = "http://127.0.0.1:8001"

REGISTER_ENDPOINT = "/auth/register/"
LOGIN_ENDPOINT = "/auth/login/"
USERS_ME_ENDPOINT = '/users/me/'

GROUPS_ENDPOINT = '/groups/'
STUDENT_ENDPOINT = '/students/'

faker = Faker()
username = faker.user_name()
password = faker.word() + "!lrltrldfAz5"

response = requests.post(
    AUTH_URL + REGISTER_ENDPOINT,
    data={'username': username,
          'password': password,
          'password_repeat': password,
          'email': faker.email()}
)
response = requests.post(
    AUTH_URL + LOGIN_ENDPOINT,
    data={'username': username,
          'password': password}
)

access_token = response.json()['access_token']

response = requests.get(
    AUTH_URL + USERS_ME_ENDPOINT,
    headers={'Authorization': f'Bearer {access_token}'})

print(response.json())

response = requests.post(
    UNIVERSITY_URL + GROUPS_ENDPOINT,
    headers={'Authorization': f'Bearer {access_token}'},
    json={'name': faker.user_name()}
)

print(response.json())

response = requests.post(
    UNIVERSITY_URL + STUDENT_ENDPOINT,
    headers={'Authorization': f'Bearer {access_token}'},
    json={'name': faker.user_name()}
)

print(response.status_code)
print(response.json())

type(response)