---
layout: "product"
nav_exclude: true
lang: "zh-CN"
permalink: "/zh-CN/guides/telegram-passcode-lock/"
view: "applock"
kind: "guide"
title: "Navo 怎么设置应用锁？忘记 Telegram 本地 PIN 怎么办？"
short: "应用锁"
search_terms: "Telegram 密码锁 Navo 忘记应用锁 PIN 重置会退出几个账号"
description: "Navo 4.3.4 开发版可在「设置 → 隐私与安全 → 应用锁」启用本机 PIN。忘记 PIN 后执行重置会退出本机所有账号。"
heading: "设置并测试离开应用后的锁定"
steps:
  - "打开「设置 → 隐私与安全 → 应用锁」，点「启用 PIN 锁」。"
  - "输入 4 到 12 位数字，再输入一次确认。避开生日和简单重复数字，妥善保管 PIN。"
  - "把 Navo 切到后台再返回。看到解锁界面后输入 PIN，确认能回到原来的聊天。"
  - "记得原 PIN 时，解锁后回到「应用锁」点「更改 PIN」，再测试一次。Telegram 登录用的两步验证密码需另行设置。"
example: "手机和电脑登录了同一账号。手机切回 Navo 需要 PIN，电脑却能直接打开。"
outcome: "应用锁只在设置它的设备上生效。若电脑也需要上锁，请在电脑端单独配置并测试。"
question: "点「忘记 PIN？」之前要确认什么？"
tip: "原 PIN 无法找回。「退出并重置」会退出本机所有账号，退出后会失去本机的秘密聊天。先确认每个账号都能重新登录。云端消息重新登录后仍可查看。"
published_on: "2026-12-21"
last_modified_at: "2026-12-21"
---
