# Insider - Selenium Task 3 - Tarık Emre Demirtaş

## How to Install & Run

## 1. Clone and Enter the Project

Use the following bash command(s):

```bash
git clone <my-repo-url> <your-directory-path>
cd <your-directory-path>
```

## 2. Install Dependencies

Use the following bash command(s):

```bash
pip install -r requirements.txt
```

## 3. Configuring Tests

There are 2 ways to configure tests:

- Use the .env file inside the project to inspect/edit any of the test parameters as you please.
- Use ```pytest -q --request_timeout=30``` or similar settings as parameters in bash commands in order to override the .env values as you please.

## 4. Running Tests

As mentioned in the previous section I've utilized pytest as a test framework to work with Requests + Python throughout the task. Therefore, all the methods mentioned in PyTest documentation found in: <https://docs.pytest.org/en/stable/how-to/usage.html> apply to this project.

**Example:**

```pytest -q```

## 5. Project Structure (Important)

Base project structure can be observed from the below tree:

```
└── 📁insider_task_3
        └── 📁hooks
            ├── applypatch-msg.sample
            ├── commit-msg.sample
            ├── fsmonitor-watchman.sample
            ├── post-update.sample
            ├── pre-applypatch.sample
            ├── pre-commit.sample
            ├── pre-merge-commit.sample
            ├── pre-push.sample
            ├── pre-rebase.sample
            ├── pre-receive.sample
            ├── prepare-commit-msg.sample
            ├── push-to-checkout.sample
            ├── sendemail-validate.sample
            ├── update.sample
        └── 📁info
            ├── exclude
        └── 📁objects
            └── 📁info
            └── 📁pack
        └── 📁refs
            └── 📁heads
            └── 📁tags
        ├── config
        ├── description
        ├── HEAD
    └── 📁tests
        ├── __init__.py
        ├── test_pet_api.py
    └── 📁utils
        ├── __init__.py
        ├── api_client.py
        ├── config.py
    ├── .env
    ├── .gitignore
    ├── conftest.py
    ├── dog.png
    ├── README.md
    └── requirements.txt
```

### 5.1 Important Files

#### 5.1.1 "tests/test_pet_api.py"

All the tasks are put into the same file in order to make the task more visible from a single base. Looking at this test file should direct you to correct api functions.

#### 5.1.2 "utils/api_client.py"

Most of the heavy duty in the task are completed within ```utils/api_client.py``` file so taking a look here is crucial for some operations.

#### 5.1.3 "conftest.py"

Base configurations for api and setting environment parameters are done in this conftest.py file.

#### 5.1.4 ".env"

Contains the parameters required throughout the test. Can be overriden by bash commands.
