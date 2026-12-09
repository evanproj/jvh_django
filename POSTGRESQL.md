# PostgreSQL setup and SQLite data migration

The project uses two databases: `student_information_db` for the default
database and `teacher_information_db` for the `teachers` database alias.
Create both databases in pgAdmin (or another PostgreSQL administration tool)
before running the application.

The PostgreSQL driver is already included in `requirements.txt`. From the
repository root, open PowerShell and set the connection settings for the
current session. The password prompt below is hidden; do not commit or share
the password.

```powershell
$credential = Get-Credential -UserName postgres -Message "PostgreSQL credentials"
$env:DB_ENGINE = "django.db.backends.postgresql"
$env:DB_USER = $credential.UserName
$env:DB_PASSWORD = $credential.GetNetworkCredential().Password
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
```

Start (or restart) Django from this same PowerShell session so the server
inherits these settings. Changing environment variables in another terminal
does not change the database configuration of an already-running server:

```powershell
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py runserver
```

To keep existing SQLite data, export it before changing the backend setting.
Use a separate PowerShell session with SQLite selected:

```powershell
$env:DB_ENGINE = "django.db.backends.sqlite3"
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py dumpdata --database default --natural-foreign --natural-primary --output students-and-shared.json
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py dumpdata --database teachers --natural-foreign --natural-primary --output teachers.json
```

Then return to the PostgreSQL-configured session above and create the schema
and load each export:

```powershell
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py migrate --database default
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py migrate --database teachers
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py loaddata --database default .\students-and-shared.json
.\.venv\Scripts\python.exe .\teacher_information_system\manage.py loaddata --database teachers .\teachers.json
```

The JSON exports contain application data, so keep them private and remove
them after verifying the imported records. The SQLite database files remain
unchanged and can be retained as backups. Set the environment variables again
in any new terminal before running Django commands or starting the server.
