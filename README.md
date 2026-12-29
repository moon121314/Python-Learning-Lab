# Python-Learning-Lab

A collection of Python learning projects and practice exercises covering data structures and algorithms, object-oriented programming, SQL, and Django.

## Repository contents

- [`DSA/`](DSA/): data structures and algorithm exercises.
- [`MLops/`](MLops/), [`OOP/`](OOP/), and [`practice/`](practice/): Python practice and object-oriented examples.
- [`python/`](python/): Python fundamentals, including exception handling.
- [`SQL/`](SQL/): example queries for filtering, sorting, aggregation, and other SQL basics.
- [`Notes/`](Notes/): study notes.
- [`Django/orm_practice/`](Django/orm_practice/): SQLite project, employees app, migrations and commands.
- `modelpilot/` is a separate Git link. This checkout has no submodule URL.

**Mission 2027 Day 05, Session 01** is next. Exercises end at Day 04.

## Run an example

Run this from the repository root with Python installed:

```bash
python DSA/binary_search/01_revision.py
```

It prints the indexes for a found value, a missing value, and an empty list:

```text
5
-1
-1
```

## Local setup

Start in the repository root with Python 3.14. Create the environment once per computer.
Activate it each session. Skip creation if your existing environment works.

macOS (zsh)

```sh
python3.14 -m venv .venv
source .venv/bin/activate
```

Windows (PowerShell)

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Both platforms

```sh
python -m pip install -r requirements.txt
python -m pip check
python DSA/binary_search/test_search.py
```

## Switching computers

Git synchronizes source code and migrations. SQLite files, PostgreSQL records,
virtual environments and secrets stay local. Back up databases separately.

On the office PC, stop Django and back up the entire working folder outside the
repository, including local migrations, .env and db.sqlite3. Inspect before pulling.

```sh
git status --short --branch
git fetch origin
git diff HEAD origin/master -- Django/orm_practice/employees/migrations
git log --oneline --left-right HEAD...origin/master
```

Only on a clean master with no local-only commits or conflicting files, run
`git pull --ff-only origin master`. Stop for local changes or divergence and
reconcile separately. Never reset or force-push to synchronize. After working,
review `git status`, stage only intended source files, review `git diff --cached`,
commit and run `git push origin master`.

### Existing Windows SQLite database

The original employee migrations were unavailable in Git. The reconstructed
0001_initial creates Employee, 0002_department_employee_department adds
Department and a nullable SET_NULL relationship, and 0003_alter_employee_department
changes it to PROTECT. SET_NULL is an assumed intermediate state.
Django records migration names, so matching names alone do not verify schema.
Compare the original files and the backed-up database schema (including indexes)
with the rebuilt migrations before migrating. Use `python manage.py showmigrations employees`
and `python manage.py sqlmigrate employees 0002` in the project directory.
If they differ, preserve both histories and reconcile on a copy before proceeding.
Avoid deleting migrations or using --fake.

## Django practice

From the root, use the following commands after the Windows checks above.
Optionally copy Django/orm_practice/.env.example to .env beside manage.py.
Set DJANGO_SECRET_KEY locally for stable sessions. A blank key generates a new
random key per process. Keep debug mode local.

```sh
cd Django/orm_practice
python manage.py check
python manage.py migrate --plan
python manage.py migrate
python manage.py seed_employees
python manage.py orm_examples
python manage.py test
cd ../..
```

The seed uses get_or_create and assigns departments by foreign key. It stops
on conflicting names or values. Sohel belongs to Engineering and Rahim to Finance.
The examples print generated SQL. Forward access drops from 3 queries to 1
with select_related. Reverse access via department.employees drops from 3 to 2
with prefetch_related. Only the isolated test database exercises protected deletion.

## PostgreSQL practice

Use a local PostgreSQL server and psql. Run `createdb mission2027` only if the
database is missing. Use your local role or add `-U your_role` and enter any
password at the prompt. From the repository root run

```sh
psql -X -v ON_ERROR_STOP=1 -d mission2027 -f SQL/00_setup.sql
psql -X -v ON_ERROR_STOP=1 -d mission2027 -f SQL/15_having.sql
```

Substitute any numbered lesson 01 through 15. Update.sql targets an unrelated
table. Setup skips existing employee names and stops on unexpected department
IDs. Check existing values manually if they differ. This dataset has eight
employees and four departments. Rahim belongs to Engineering here.
