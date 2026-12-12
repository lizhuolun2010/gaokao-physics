# 高考物理仿真实验室

[打开内置题库](https://lizhuolun2010.github.io/gaokao-physics/)，按年份和考区选题、播放或步进。顶部的「ZIP 工作台」可导入自制题包。[题目仿真开发指南](https://lizhuolun2010.github.io/gaokao-physics/simulation-guide.html) 提供可直接运行的示例和验收方法。

## 发布

在本仓库创建 Release 草稿，附上通过验证的 `physics-animation-site.zip`。发布 Release 后，工作流会构建网页 artifact。若仓库已启用 Pages，同一次运行还会部署网站。首次启用 Pages 后，在 Actions 的 **Publish GitHub Pages** 工作流中选择已发布的标签并勾选部署即可上线。

本地使用 `python prepare_site.py physics-animation-site.zip public` 生成相同的静态站点。输出目录应为新目录。
