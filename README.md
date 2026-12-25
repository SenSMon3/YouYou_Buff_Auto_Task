# YouYou_Buff_Auto_Task

A local price watcher for YouYou listings. Pick an item template, pattern number and maximum wear. The worker checks the listings on a timer and can email you when it finds a match.

![Local settings with the polling interval set to 17 minutes](docs/settings.png)

## Open the settings page

From the repository root, start the API with Python 3.10 or newer.

~~~sh
python -m pip install -r requirements.txt
python yy_fast.py
~~~

Open a second terminal in the repository root. You'll need Node.js and npm for the React app.

~~~sh
cd youyou_react
npm ci
npm start
~~~

At [localhost:3000](http://localhost:3000), add an item under **商品模板** or change the interval under **检查间隔**. Refresh to check that the new value was saved. The default interval is 10 minutes.

The [local API](http://127.0.0.1:8001/docs) and settings page work without a marketplace login. Keep port 8001 private. Polling starts when you run the worker.

## Start the worker

Set `YY_TOKEN` in the worker's environment. In [PowerShell 7.1 or newer](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/read-host#-maskinput), you can enter it at a masked prompt.

~~~powershell
$env:YY_TOKEN = Read-Host 'YY_TOKEN' -MaskInput
python yy_task.py
~~~

If the API is already running, start only `yy_task.py`. Otherwise, `python main_yy.py` starts the API and worker together.

Each process reads its own environment. Restart the affected process after changing settings. The UI can tell whether the API sees a token. The worker checks whether the marketplace accepts it.

## Storage and email

| Variable | Purpose |
| --- | --- |
| `YY_DATABASE_URL` | Defaults to `youyou.sqlite3` in the project directory. For MySQL, give the API and worker the same SQLAlchemy URL using `mysql+pymysql`. |
| `YY_SMTP_HOST`, `YY_SMTP_PORT` | Outgoing SMTP server over SSL. The default port is 465. |
| `YY_SMTP_USER`, `YY_SMTP_PASSWORD` | Sender account and mail app password. |
| `YY_MAIL_TO` | Recipient address. |
| `BUFF_COOKIE` | Used only by the older BUFF script, `main.py`. |

Leave email settings empty for terminal output only. With email configured, a matching listing or failed login check triggers a message. Empty results don't.

The app reads process environment variables directly. It doesn't load `.env`, `cookie.txt` or credentials from the old database fields. Revoke any credentials previously committed to a repository.

## Tests

~~~sh
python -m unittest -v test
cd youyou_react
npm test -- --watchAll=false
npm run build
~~~

The backend tests use temporary SQLite storage and stub out login and email. They run without a live marketplace account.
