# YouYou_Buff_Auto_Task

以前写来盯饰品报价的。把想看的模板、图案编号和磨损上限填好，隔一会儿查一次。碰到符合条件的报价，可以发封邮件给自己。

「史山项目，能跑是唯一的优点。」这话先留着。想先试试页面的话，不用填账号。

![本地设置页，把检查间隔改成 17 分钟](docs/settings.png)

## 先开页面

用 Python 3.10 以上，在项目根目录运行下面两条命令。

```sh
python -m pip install -r requirements.txt
python yy_fast.py
```

再开一个终端，从项目根目录进入前端目录。这里需要 Node.js 和 npm。

```sh
cd youyou_react
npm ci
npm start
```

打开 [localhost:3000](http://localhost:3000)。在「商品模板」里加一条，回到「检查间隔」改个分钟数，刷新以后还在。默认每 10 分钟查一次，只有启动后台任务才会开始查。

接口在本机 8001 端口，也可以看[接口文档](http://127.0.0.1:8001/docs)。本地用就行，别把这个端口对外开放。

## 开始查报价

把 `YY_TOKEN` 设到运行后台的环境里。用 [PowerShell 7.1 以上](https://learn.microsoft.com/powershell/module/microsoft.powershell.utility/read-host#-maskinput)可以这样输入，不用把值写进命令历史。

```powershell
$env:YY_TOKEN = Read-Host 'YY_TOKEN' -MaskInput
python yy_task.py
```

如果还没开接口，直接运行 `python main_yy.py` 就能把接口和任务一起启动。已经开了 `yy_fast.py` 就只需要 `yy_task.py`。改了环境变量要重启对应进程。

网页上显示「已设置」只说明接口进程读到了配置。实际登录由后台任务检查。两个终端各有自己的环境变量，分开启动时要留意这一点。

## 其他设置

| 环境变量 | 什么时候填 |
| --- | --- |
| `YY_DATABASE_URL` | 默认存在项目目录下的 `youyou.sqlite3`。要接回原来的 MySQL，给接口和任务设置同一个 SQLAlchemy 连接地址，驱动用 `mysql+pymysql`。 |
| `YY_SMTP_HOST`、`YY_SMTP_PORT` | 要收邮件才需要。用 SMTP over SSL，端口默认 465。 |
| `YY_SMTP_USER`、`YY_SMTP_PASSWORD` | 发件邮箱和它的 SMTP 授权码。 |
| `YY_MAIL_TO` | 收件邮箱。 |
| `BUFF_COOKIE` | 只给旧的 `main.py` 用，跟上面的悠悠任务无关。 |

不配邮件就只在终端看结果。没找到符合条件的报价，不发空邮件。登录检查失败时，如果配了邮件，会收到一封提醒。

程序直接读环境变量，不会自动加载 `.env`。旧数据库里的登录字段还在，新版不再读它。旧的 `cookie.txt` 也不用了。以前放到代码里的登录信息如果还有效，记得先到对应服务换掉。

## 本地测试

```sh
python -m unittest -v test
cd youyou_react
npm test -- --watchAll=false
npm run build
```

测试用临时 SQLite，登录和邮件都用模拟数据。实际能不能查到，取决于平台接口和你自己的登录状态。
