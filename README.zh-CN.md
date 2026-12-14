# Navo

[English](README.md) | **简体中文**

独立、非官方的 **Android / iOS / Windows / macOS** 跨平台即时通讯客户端。使用现有 Telegram 账号登录 — 基于 **Flutter** 与 **[TDLib](https://core.telegram.org/tdlib)** 构建。

## 下载 Navo

选择你的平台，一键安装 Navo。

<table width="100%">
  <tr>
    <td align="center" width="33%">
      <a href="https://play.google.com/store/apps/details?id=im.navo.app">
        <img src="https://play.google.com/intl/en_us/badges/static/images/badges/en_badge_web_generic.png" alt="前往 Google Play 下载 Navo" height="56">
      </a>
      <br>
      <strong>Android</strong><br>
      <a href="https://play.google.com/store/apps/details?id=im.navo.app"><strong>从&nbsp;Google&nbsp;Play&nbsp;安装&nbsp;→</strong></a>
    </td>
    <td align="center" width="34%">
      <a href="https://testflight.apple.com/join/mC3AXH8K">
        <img src="https://testflight.apple.com/images/testflight-iOS-400x400_1x_40.png" alt="通过 TestFlight 加入 Navo 公测" width="64" height="64">
      </a>
      <br>
      <strong>iPhone、iPad 与 Mac</strong><br>
      <a href="https://testflight.apple.com/join/mC3AXH8K"><strong>加入&nbsp;TestFlight&nbsp;公测&nbsp;→</strong></a>
    </td>
    <td align="center" width="33%">
      <a href="https://github.com/NavoMessenger/Navo/releases/latest">
        <img src="https://img.shields.io/badge/GitHub-Releases-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="从 GitHub Releases 下载 Navo" height="40">
      </a>
      <br><br>
      <strong>Windows 与 macOS</strong><br>
      <a href="https://github.com/NavoMessenger/Navo/releases/latest"><strong>下载最新安装包&nbsp;→</strong></a>
    </td>
  </tr>
</table>

<p align="center">
  <a href="https://www.navo.im/zh-CN/download.html"><strong>查看全部下载方式与安装帮助 →</strong></a>
</p>

> **免责声明** — Navo 是一个**独立、非官方**项目，**与 Telegram 无隶属、背书或关联关系**。"Telegram" 为其各自所有者的商标。请自行承担风险，并遵守 Telegram 的[服务条款](https://telegram.org/tos)与 [API 条款](https://core.telegram.org/api/terms)。

## 手机与 macOS

<p align="center">
  <a href="docs/images/preview/mobile/chats.webp"><img src="docs/images/preview/mobile/chats.webp" width="23%" alt="Navo · 手机 · 聊天列表" /></a>
  <a href="docs/images/preview/mobile/chat.webp"><img src="docs/images/preview/mobile/chat.webp" width="23%" alt="Navo · 手机 · 对话" /></a>
  <a href="docs/images/preview/mobile/drawer.webp"><img src="docs/images/preview/mobile/drawer.webp" width="23%" alt="Navo · 手机 · 账号" /></a>
  <a href="docs/images/preview/mobile/moments.webp"><img src="docs/images/preview/mobile/moments.webp" width="23%" alt="Navo · 手机 · 动态" /></a>
</p>

<p align="center">
  <a href="docs/images/preview/macos/chat.webp"><img src="docs/images/preview/macos/chat.webp" width="31%" alt="Navo · macOS · 对话" /></a>
  <a href="docs/images/preview/macos/drawer.webp"><img src="docs/images/preview/macos/drawer.webp" width="31%" alt="Navo · macOS · 聊天文件夹" /></a>
  <a href="docs/images/preview/macos/moments.webp"><img src="docs/images/preview/macos/moments.webp" width="31%" alt="Navo · macOS · 动态" /></a>
</p>

<p align="center"><em>界面示意图，实际显示以应用为准。</em></p>

## 快速开始

1. **Android** — 从 [Google Play](https://play.google.com/store/apps/details?id=im.navo.app) 安装，或从 [Latest Release](https://github.com/NavoMessenger/Navo/releases/latest) 下载 APK。
2. **iOS** — 通过 [TestFlight](https://testflight.apple.com/join/mC3AXH8K) 加入公开测试。
3. **Windows / macOS** — 从 [Latest Release](https://github.com/NavoMessenger/Navo/releases/latest) 下载安装包；Apple 用户也可在有兼容构建时加入 [TestFlight 公测](https://testflight.apple.com/join/mC3AXH8K)。
4. **详细说明** — 见 [docs/zh-CN/download.md](docs/zh-CN/download.md) 或[官网下载页](https://www.navo.im/zh-CN/download.html)。

## 全部下载方式

| 平台 | 获取方式 | 状态 |
|------|----------|------|
| **Android** | [Google Play](https://play.google.com/store/apps/details?id=im.navo.app) · [Release APK](https://github.com/NavoMessenger/Navo/releases/latest) | 可用 |
| **Windows** | [GitHub Release](https://github.com/NavoMessenger/Navo/releases/latest)（`.exe` / `.msi`） | 可用 |
| **macOS** | [GitHub Release](https://github.com/NavoMessenger/Navo/releases/latest)（`.dmg` / `.zip`） | 可用 |
| **iOS** | [TestFlight](https://testflight.apple.com/join/mC3AXH8K) | 公开测试中 |

iOS 目前通过 [TestFlight](https://testflight.apple.com/join/mC3AXH8K) 提供公开测试。打开邀请后，Apple 会显示当前名额与设备兼容情况。开发者如需自行构建 iOS（需 Apple Developer Program），见 [docs/build.md#ios](docs/build.md#ios)。

- 官网：<https://www.navo.im>
- 隐私政策：<https://www.navo.im/zh-CN/privacy.html>
- 服务条款：<https://www.navo.im/terms.html>

## 功能

使用现有 Telegram 账号登录，在简洁、专注的界面中与好友和群组聊天。继续使用你已熟悉的 Telegram 网络 — 体验更轻量的客户端。

- 聊天列表与实时会话更新
- 贴纸与动态贴纸（`.tgs` / `.webm`）
- 语音消息、图片、文件与媒体
- 投票、清单与位置分享
- 联系人、个人资料与 Stories 风格动态
- 一对一语音与视频通话
- 浅色 / 深色主题，以及可自定义应用图标
- 注重隐私的功能，如关键词屏蔽与举报工具

## 路线图

- **Android** — 已上架 Google Play
- **Windows / macOS** — 通过 [GitHub Releases](https://github.com/NavoMessenger/Navo/releases/latest) 提供预编译包
- **iOS** — 已通过 [TestFlight](https://testflight.apple.com/join/mC3AXH8K) 公开测试，App Store 正式版筹备中
- 欢迎通过 Issue 与 Pull Request 参与贡献

## 为什么开源

Navo 开源，便于你检查它如何通过 TDLib 连接 Telegram、审计与隐私相关的行为，并在商店页面之外建立信任。本项目在开源上游基础上独立演进，不含第三方应用的专有资源。

## 从源码构建

**普通用户请优先使用 [GitHub Releases](https://github.com/NavoMessenger/Navo/releases/latest)。** 从源码构建面向开发者与贡献者。

需要为 Android、Windows 或 macOS 编译？请参阅完整指南：

**[docs/build.md](docs/build.md)** — 环境依赖、Telegram API 凭证、原生 TDLib 构建、签名与 CI。

iOS 构建需 Apple Developer Program 会员资格；普通用户可通过 [TestFlight](https://testflight.apple.com/join/mC3AXH8K) 安装当前公开测试版。

## 架构（简要）

- **Flutter** UI（`lib/`），状态管理使用 `provider` + `ChangeNotifier`
- **TDLib** 通过 Dart FFI（`lib/tdlib/`）；各平台的原生 `libtdjson` **从源码编译**（不提交到仓库）
- 自适应浅色 / 深色主题；Cupertino / 自定义 UI 组件

## 社区

如果觉得 Navo 有帮助，欢迎 **[Star 本仓库](https://github.com/NavoMessenger/Navo)**，让更多人发现它。问题与建议请到 [Issues](https://github.com/NavoMessenger/Navo/issues) 反馈。

## 许可与致谢

Navo 基于 **[Mithka](https://github.com/iebb/mithka)**（作者 [iebb](https://github.com/iebb)）二次开发，感谢其提供的 Flutter + TDLib 开源基础（BSD-3-Clause）。Navo 作为独立项目继续演进，拥有自有品牌与平台支持。TDLib © Telegram，按其自身许可使用。本项目不包含任何第三方应用的专有资源或商标。

---

Navo **与 Telegram 无隶属、背书或关联关系**。"Telegram" 为其各自所有者的商标。Navo 是非官方客户端。使用 Telegram 网络须遵守 Telegram 服务条款。你有责任遵守适用法律与 Telegram 规则。

[隐私政策](https://www.navo.im/zh-CN/privacy.html) · [服务条款](https://www.navo.im/terms.html) · [官网](https://www.navo.im)
