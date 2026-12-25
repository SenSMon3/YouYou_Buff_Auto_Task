# 本地设置页

在这里改检查间隔，或者增删要看的商品。登录信息留在后端。

先按[项目说明](../README.md)启动本地接口，再在这个目录里运行下面两条命令。

```sh
npm ci
npm start
```

浏览器打开 [localhost:3000](http://localhost:3000)。页面连的是本地 8001 端口。只有后端切换到新版本，网页才能读到配置状态。

运行 `npm test -- --watchAll=false` 检查设置页，`npm run build` 生成静态文件。
