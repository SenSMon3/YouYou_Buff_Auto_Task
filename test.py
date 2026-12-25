"""Use only a fresh database and in-process fakes, even on a configured machine."""
import io
import os
from contextlib import redirect_stdout
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
import requests
from sqlalchemy import inspect

import main
from youyou_config import ConfigError, buff_cookie, mail_settings, yy_token
from yyAccount import yyAccount

_temp = tempfile.TemporaryDirectory()
_path = Path(_temp.name, "test.sqlite3")
with patch.dict(os.environ, YY_DATABASE_URL="sqlite:///" + _path.as_posix()):
    from sql_tool import data_operation as db
    import yy_fast
    import yy_task
    import main_yy


def tearDownModule():
    db.db_manager.engine.dispose()
    _temp.cleanup()


class OfflineTest(unittest.TestCase):
    def setUp(self):
        if Path(db.db_manager.engine.url.database).resolve() != _path.resolve():
            self.fail("For safety, run the test in a fresh Python process")
        local = patch.dict(os.environ)
        local.start()
        self.addCleanup(local.stop)
        for name in list(os.environ):
            if name.startswith(("YY_", "BUFF_")):
                del os.environ[name]
        for name in ("requests.sessions.Session.request", "smtplib.SMTP_SSL"):
            blocked = patch(name, side_effect=AssertionError("unexpected connection"))
            blocked.start()
            self.addCleanup(blocked.stop)
        db.db_manager.Base.metadata.drop_all(db.db_manager.engine)
        db.init_tables()

    def test_missing_config_stops_worker_and_launcher(self):
        with patch("yy_task.yyAccount") as account, patch("main_yy.subprocess.Popen") as launch:
            for run in (yy_task.main, main_yy.main):
                with self.assertRaisesRegex(SystemExit, "YY_TOKEN"):
                    run()
            account.assert_not_called()
            launch.assert_not_called()

    def test_token_without_duplicate_prefix(self):
        for value in ("  demo  ", "Bearer demo", "bearer demo"):
            os.environ["YY_TOKEN"] = value
            self.assertEqual(yyAccount(yy_token()).headers["authorization"], "Bearer demo")
        for value in (" ", "Bearer ", "sample\nother", "two words"):
            os.environ["YY_TOKEN"] = value
            with self.assertRaises(ConfigError):
                yy_token()

    def test_cookie_is_local_only(self):
        with self.assertRaisesRegex(ConfigError, "BUFF_COOKIE"):
            buff_cookie()
        os.environ["BUFF_COOKIE"] = "demo"
        self.assertEqual(buff_cookie(), "demo")
        with TestClient(main.app) as client:
            self.assertEqual(client.get("/read/cookie").status_code, 404)
            self.assertEqual(client.post("/write/cookie").status_code, 404)

    def test_legacy_value_not_loaded_or_returned(self):
        db.db_manager.add_record(db.baseInfo, token="legacy", taskTime=15)
        self.assertIn("token", inspect(db.getBaseInfo()).unloaded)
        with TestClient(yy_fast.app) as client:
            info = client.get("/get/baseInfo").json()["data"]
            self.assertEqual(info, {"taskTime": 15, "tokenConfigured": False})
            os.environ["YY_TOKEN"] = "temporary"
            self.assertEqual(client.post("/add/baseInfo", json={"taskTime": 21}).status_code, 200)
            result = client.get("/get/baseInfo")
            self.assertEqual(result.json()["data"], {"taskTime": 21, "tokenConfigured": True})
            self.assertNotIn("temporary", result.text)
            self.assertNotIn("legacy", result.text)
        with db.db_manager.engine.connect() as conn:
            self.assertEqual(conn.exec_driver_sql("SELECT token FROM baseInfo").scalar_one(), "legacy")

    def test_old_form_is_refused_without_echo(self):
        with TestClient(yy_fast.app) as client:
            result = client.post("/add/baseInfo", json={"token": "old-form", "taskTime": 8})
            self.assertEqual(result.status_code, 422)
            self.assertNotIn("old-form", result.text)
            self.assertIsNone(db.getBaseInfo())
            for invalid in (0, -1, 0.5, True):
                self.assertEqual(client.post("/add/baseInfo", json={"taskTime": invalid}).status_code, 422)

    def test_new_database_and_goods_list(self):
        with TestClient(yy_fast.app) as client:
            self.assertEqual(client.get("/get/baseInfo").json()["data"]["taskTime"], 10)
            self.assertEqual(client.post("/add/baseInfo", json={"taskTime": 4}).status_code, 200)
            with db.db_manager.engine.connect() as conn:
                self.assertEqual(conn.exec_driver_sql("SELECT token FROM baseInfo").scalar_one(), "")
            goods = dict(gameId="1", listSortType="0", listType="2", paintSeed="313&20&13",
                         sortType="1", templateId="123", abrade=0.3)
            self.assertEqual(client.post("/add/site/goods", json=goods).status_code, 200)
            item, = client.get("/get/site/goods").json()["data"]
            self.assertEqual(item["paintSeed"], goods["paintSeed"])
            self.assertEqual(client.post("/delete/site/goods", json=item["id"]).status_code, 200)
            self.assertEqual(client.get("/get/site/goods").json()["data"], [])

    def test_login_errors_are_quiet(self):
        account = yyAccount("demo")
        buf = io.StringIO()
        with redirect_stdout(buf), patch("yyAccount.requests.get") as get:
            get.return_value.status_code = 200
            get.return_value.json.return_value = {"code": 1, "msg": "sensitive"}
            self.assertFalse(account.isTokenOk())
            self.assertFalse(get.call_args.kwargs["allow_redirects"])
            get.side_effect = requests.RequestException("sensitive")
            self.assertFalse(account.isTokenOk())
        self.assertNotIn("sensitive", buf.getvalue())

    def test_mail_is_optional(self):
        self.assertIsNone(mail_settings())
        os.environ["YY_SMTP_USER"] = "demo"
        with self.assertRaisesRegex(ConfigError, "YY_SMTP_HOST"):
            mail_settings()
        os.environ.update(YY_SMTP_HOST="smtp.invalid", YY_SMTP_PASSWORD="fake",
                          YY_MAIL_TO="receiver", YY_SMTP_PORT="70000")
        with self.assertRaisesRegex(ConfigError, "YY_SMTP_PORT"):
            mail_settings()
        os.environ["YY_SMTP_PORT"] = ""
        self.assertEqual(mail_settings().port, 465)
        self.assertNotIn("fake", repr(mail_settings()))

    def test_mail_only_for_matching_offers(self):
        os.environ.update(YY_TOKEN="demo", YY_SMTP_HOST="smtp.invalid",
                          YY_SMTP_USER="sender", YY_SMTP_PASSWORD="fake", YY_MAIL_TO="receiver")
        db.addSiteGoods("1", "0", "2", "313&20&13", "1", "123", 0.3, None)
        with patch("yy_task.yyAccount") as ctor, patch("yy_task.time.sleep"), \
                patch("EmailOP.smtplib.SMTP_SSL") as smtp, redirect_stdout(io.StringIO()):
            account = ctor.return_value
            account.isTokenOk.return_value = True
            account.get_sell_order.return_value = []
            self.assertEqual(yy_task.runTask(), 0)
            smtp.assert_not_called()
            account.get_sell_order.side_effect = [[], [{"price": 12, "abrade": 0.15}], []]
            self.assertEqual(yy_task.runTask(), 1)
            server = smtp.return_value.__enter__.return_value
            server.login.assert_called_once_with("sender", "fake")
            mail = server.send_message.call_args.args[0]
            self.assertIn("123 - 售卖价格: 12", mail.get_content())
            self.assertNotIn("fake", mail.as_string())


if __name__ == "__main__":
    unittest.main()
