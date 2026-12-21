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
description: "在 Navo 的「导出历史记录」里选择起止日期。只导出文字会得到 TXT，勾选媒体后会生成包含记录和符合条件附件的 ZIP。"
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
---
