---
layout: "product"
nav_exclude: true
lang: "zh-CN"
permalink: "/zh-CN/guides/telegram-export-chat-history/"
view: "export"
kind: "guide"
title: "Telegram 怎么按日期导出聊天记录和图片？"
short: "导出聊天记录"
search_terms: "Telegram 导出聊天记录 怎么只导出电报群某段日期的消息和图片"
description: "Navo 4.3.4 开发版可按日期把 Telegram 聊天导出为 TXT 或 ZIP。官网 Android 4.3.3 安装包没有「导出历史记录」菜单。"
heading: "限定日期、媒体类型和单个文件大小"
steps:
  - "回到完整聊天，在顶部菜单点「导出历史记录」。按设备本地日期选开始和结束日，两天都包含在内。"
  - "只要文字就关掉「媒体」。需要图片就展开媒体列表，只保留照片，选好「最大文件大小」。限制按单个附件计算。"
  - "开始导出，保留当前账号和聊天，选好保存位置。打开 ZIP 里的 history.txt 核对消息，文件时间戳用 UTC，可能与本地日期相差一天。"
example: "要整理 6 月 1 日至 3 日的活动照片，可只选照片，单个文件上限设为 10 MB。8 MB 的可保存照片符合条件，12 MB 的照片会被跳过。"
question: "为什么没有导出选项，或者记录里少了消息？"
tip: "秘密聊天和开启内容保护的会话不提供导出。自毁、受保护或不允许保存的消息会跳过。附件缺失时还要核对文件大小和所选类型。"
published_on: "2026-12-21"
last_modified_at: "2026-12-21"
check: "东八区 6 月 1 日凌晨 00:30 的消息按本地日期归入 6 月 1 日。在 history.txt 中要找 5 月 31 日 16:30，时间末尾的 Z 表示 UTC。"
---
