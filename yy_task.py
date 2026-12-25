"""Run the existing item checks with credentials supplied by the local process."""
import random
import smtplib
import time

from EmailOP import send_mail
from sql_tool.data_operation import getSiteGoods, init_tables, interval_minutes
from youyou_config import ConfigError, mail_settings, yy_token
from yyAccount import yyAccount


def notify(settings, subject, text):
    if settings is None:
        return
    try:
        send_mail(settings, subject, text)
    except (OSError, smtplib.SMTPException, ValueError):
        # Server responses sometimes include addresses and login details.
        print("邮件没发出去，请检查 SMTP 设置。")


def runTask():
    token = yy_token()
    mail = mail_settings()
    account = yyAccount(token=token)
    if not account.isTokenOk():
        status = "这次没能确认登录状态，请检查网络和 YY_TOKEN。"
        print(status)
        notify(mail, "悠悠有品登录检查失败", status)
        return 0

    matches = []
    for row in getSiteGoods():
        item = vars(row)
        for seed in item["paintSeed"].split("&"):
            time.sleep(random.randint(5, 10))
            for offer in account.get_sell_order(item, seed) or []:
                if float(offer["abrade"]) < item["abrade"]:
                    label = item.get("remark") or item["templateId"]
                    matches.append(f"{label} - 售卖价格: {offer['price']}")

    print(f"这次找到 {len(matches)} 条符合条件的报价。")
    if matches:
        notify(mail, "悠悠有品报价", "\n".join(matches))
    return len(matches)


def scheduled_task():
    while True:
        runTask()
        time.sleep(interval_minutes() * 60)


def main():
    # Validate first, before opening a database or contacting a service.
    try:
        yy_token()
        mail_settings()
    except ConfigError as exc:
        raise SystemExit(str(exc)) from None
    init_tables()
    scheduled_task()


if __name__ == "__main__":
    main()
