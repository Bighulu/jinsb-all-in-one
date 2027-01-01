# jinsb 汉化合集

去重 + 汉化的 jinsb 插件源，共 **89 个插件**。插件名称、介绍、分类和设置项已汉化为简体中文；插件脚本未做任何修改，作者与版本保持原样。

## 添加源

在 jinsb 中打开 **Sources（源）→ +**，粘贴：

```
https://raw.githubusercontent.com/Bighulu/jinsb-all-in-one/main/repo.json
```

## 汉化说明

- 名称、介绍、分类、设置项标题与说明：已汉化。
- 下拉选项的值保持英文原样（脚本按这些值匹配，改动会导致功能失效）；每个插件的介绍末尾附有「选项对照」中文说明。
- 脚本（script）与原版逐字节一致，未做任何改动。

## 来源与致谢

本合集是多个公开源去重后的汇总，插件版权与许可证归原作者所有（GPL-3.0 / AGPL-3.0 / MIT 等，以各插件原说明为准）：

- [John Herry Repo](https://github.com/minhdepzai11200-hash/John-Herry-Repo) — 78 个插件
- [Alaaaya / jinsb-source](https://github.com/Alaaaya/jinsb-source) — 图标名称淡化、隐藏页面圆点
- [NightVibes33 / jinsb](https://github.com/NightVibes33/jinsb) — 应用多容器 Lite
- [Jond_ie](https://jond-ie.github.io/jinsb-repo/) — 应用数据管理、移除 App 资源库、隐藏 Dock 背景、隐藏 Home 横条
- [a2058668308-oss / jinsb-source](https://github.com/a2058668308-oss/jinsb-source) — 微信消息防撤回、隐藏序列号、灵动岛偏移、Metal HUD 显示、取消锁屏压暗、动画速率调整、Liquid Glass 调节
- [Ginsu (noahlittle.net)](https://noahlittle.net/jinsb/repo.json) — 一键清理后台
- [elixss / jinsb-source](https://github.com/elixss/jinsb-source) — Duo 左手模式
- [YangJiiii (dangdi.dev)](https://dangdi.dev/jinsb/) — 灵动岛通知

英文原名清单见 [PLUGINS-EN.md](PLUGINS-EN.md)，用于后续添加新插件时对比去重。

## 后续添加新插件

先用查重脚本对比新源与本合集，只加入不重复的：

```
python3 tools/check_duplicates.py <新源 repo.json 的 URL 或本地文件> [...]
```

脚本按插件 `id` 对比，输出重复与新增清单。
