import os
from dotenv import load_dotenv
from label_studio_sdk.client import LabelStudio

load_dotenv()

LABEL_STUDIO_URL = os.getenv('LABEL_STUDIO_URL')
API_KEY = os.getenv('LABEL_STUDIO_API_KEY') # bearer token, does not expire here
PROJECT_ID = os.getenv('PROJECT_ID')

# Connect to the Label Studio API and check the connection
client = LabelStudio(base_url=LABEL_STUDIO_URL, api_key=API_KEY)

me = client.users.whoami()
print("username:", me.username)
print("email:", me.email)

task = client.tasks.create(
    project=PROJECT_ID,
    data={"text": "I absolutely love this!"}  # key 'text' matches value="$text" in your config
)
print('Task 1 created.')

tasks = [
    {"text": "Hello world"},
    {"text": "Hello Label Studio"},
    {"text": "What a beautiful day"},
]

resp = client.projects.import_tasks(
    id=PROJECT_ID,
    request=tasks,
    return_task_ids=True,
)
print(resp)
print('3 tasks created.')
