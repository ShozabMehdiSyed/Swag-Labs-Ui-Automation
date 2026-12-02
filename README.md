# Web UI Test Automation Framework

Playwright + pytest-bdd (Gherkin) + Allure, with test data from **Excel**, **SQLite** and a **live Redis**.
Application under test: <https://www.saucedemo.com> (login, sort/search products, cart, checkout form).

## Project structure

```
features/          Gherkin files (.feature)  -> WHAT we test
tests/             Step definitions          -> glue; creates the page objects
steps/             Steps shared by many features (login)
pages/             Page Object Model         -> HOW we talk to each page
data_sources/      Excel / Database / Redis readers + DataManager
scripts/seed_data.py   Creates Excel + SQLite and loads data into Redis
config/settings.py     URL, Redis host/port, file paths
conftest.py        `data` fixture + screenshot-on-failure
.github/workflows/ci.yml   CI pipeline
```

## Setup

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install                                     # downloads browsers
docker compose up -d                                   # starts live Redis on :6379
python scripts/seed_data.py                            # loads test data
```

## Run

```bash
pytest                                        # chromium, headless
pytest --headed                               # watch the browser
pytest --browser firefox --browser chromium   # several browsers
pytest tests/test_login.py                    # one file
pytest -k "Excel"                             # by name
```

## Allure report

```bash
npm install -g allure-commandline     # needs Java
allure serve allure-results           # opens report in the browser
```
Every CI run builds the report; on `main` it is published to GitHub Pages
(Settings -> Pages -> Source: **GitHub Actions**). Failed tests get a screenshot attached.

## How one test flows

```
login.feature  ->  tests/test_login.py step  ->  LoginPage(page).login(...)
                         |
                         +-> data.get_user("standard_user")   # Excel
```
Example step (page object is created right inside the step):

```python
@when(parsers.parse('I login with "{user_key}" user from Excel'))
def login_with_excel_user(page, data, user_key):
    user = data.get_user(user_key)            # data from Excel
    login_page = LoginPage(page)              # POM object
    login_page.login(user["username"], user["password"])
```

## Writing a new test
1. Add a scenario to a `.feature` file (use `Scenario Outline` + `Examples` for multiple data sets).
2. Add a method to the right class in `pages/` (or a new page class).
3. Add the step in `tests/test_<name>.py`: create the page object, call its methods.
4. Need new data? Add a row to Excel / table to SQLite / key to Redis in `scripts/seed_data.py`, and a getter in `DataManager`.

## Data sources

| Source   | Used for                       | Reader                         |
|----------|--------------------------------|--------------------------------|
| Excel    | login users                    | `data_sources/excel_reader.py` |
| SQLite   | product names                  | `data_sources/database_reader.py` |
| Redis    | checkout form data (live)      | `data_sources/redis_reader.py` |

Redis is a real server (no fakes). If it is not running, tests stop with a clear error.
Change host/port with `REDIS_HOST` / `REDIS_PORT`.

## Design decisions
- **POM**: UI selectors live only in `pages/`; if the UI changes, we fix one file.
- **BDD**: feature files are readable by non-programmers and drive data-driven runs via `Scenario Outline`.
- **DataManager**: tests never open Excel/DB/Redis directly, so a new source = one new reader.
- **Explicit page objects in steps**: every step shows which page it uses.
- **Python**: short, readable code; browsers/platforms come from Playwright (`--browser`) and the CI matrix.

## Adding a browser / platform
`pytest --browser webkit`, or add `webkit` to the matrix in `ci.yml`.
(Redis `services:` in GitHub Actions run on Linux runners only.)

See [docs/GITHUB_GUIDE.md](docs/GITHUB_GUIDE.md) for the team workflow.
