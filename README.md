# 高考物理仿真实验室

GitHub Pages 发布路径为 `/gaokao-physics/`。首页打开 ZIP 工作台，可下载示例或完整题包，导入后播放、步进或查看速度图。「内置真题」打开按年份、考区组织的题库。

## 发布

在本仓库创建 Release 草稿，附上通过验证的 `physics-animation-site.zip`。发布 Release 后，工作流会构建网页 artifact。若仓库已启用 Pages，同一次运行还会部署网站。首次启用 Pages 后，在 Actions 的 **Publish GitHub Pages** 工作流中选择已发布的标签并勾选部署即可上线。

本地使用 `python prepare_site.py physics-animation-site.zip public` 生成相同的静态站点。输出目录应为新目录。
