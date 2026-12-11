# 高考物理仿真实验室

GitHub Pages 发布路径为 `/gaokao-physics/`。首页打开 ZIP 工作台，可下载示例或完整题包，导入后播放、步进或查看速度图。「内置真题」打开按年份、考区组织的题库。

## 发布

在本仓库创建 Release 草稿，附上通过验证的 `physics-animation-site.zip`。在 Actions 的 **Publish GitHub Pages** 工作流中选择草稿标签，可以预先构建网页 artifact。发布 Release 后，工作流将同一份网页构建部署至 GitHub Pages。也可手动选择已发布标签并勾选部署来重试。

本地使用 `python prepare_site.py physics-animation-site.zip public` 生成相同的静态站点。输出目录应为新目录。
