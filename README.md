# 展开右侧音波替换
作者 **pgg** · 0.1.0 **独立实验原型，尚未真机验证**

仅在播放音频、解锁、识别到顶部展开的音乐卡片及唯一右上角原生附件、素材加载成功时替换。关闭、收起、锁定、播放状态失效时恢复原附件。不会添加系统灵动岛，不替换紧凑态、锁屏或控制中心；不使用浮窗冒充展开态。

设置中导入并选用图片/GIF/静音视频，然后开启开关。开关默认关闭。素材库支持预览、选用、重命名、删除；速度、大小、偏移、透明度可调。数据独立存放于 /var/mobile/Library/ExpandedWaveformPgg。

## 兼容性
部署目标 iOS 15.0，声明目标范围 15.0–17.3.1。Rootless 与 RootHide 分开构建，各含 arm64/arm64e。**CPU slice/编译通过不等于全机型或所有系统已适配。** 原生岛主要存在于特定 iOS16+ iPhone；无岛机型、iOS15、iPad、第三方岛移植未验证，缺少 SAUIElementView 宿主时不工作。私有类和识别规则均需真机证据，可能保持原音波不替换。

先备份，在测试设备安装匹配环境的包，重启 SpringBoard。使用小型 PNG 测试展开/收起、暂停/继续、锁屏/解锁、切换歌曲、启停与卸载。异常进入越狱安全模式卸载。不要把实验包用于无法恢复的主设备。

## 来源
独立原型基于 Jsxl-png/IslandCanvas 的 MIT 媒体、设置、恢复和宿主 hook 模块，保留 LICENSE 与原版权。本次由 pgg 改为展开态匹配、独立命名空间及原创绘制图标。
用户提供 Expanded-Right-Waveform-1.2.6-90 摘包作为需求/行为参考，未复制或分发其汇编代码；不依赖其缺失宿主工程。

商城图标：artwork/store-icon.png；设置图标：prefs/Resources/icon*.png。
构建：Theos + iPhoneOS16.5 SDK，运行 sh build-packages.sh rootless 或 roothide。GitHub Actions 生成两种 DEB。
