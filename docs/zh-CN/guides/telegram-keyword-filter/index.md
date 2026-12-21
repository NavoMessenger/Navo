---
layout: "product"
nav_exclude: true
lang: "zh-CN"
permalink: "/zh-CN/guides/telegram-keyword-filter/"
view: "filter"
kind: "guide"
title: "怎么在 Navo 按关键词屏蔽 Telegram 群里的广告？"
short: "关键词过滤"
search_terms: "Telegram 屏蔽关键词 Navo 怎么过滤群里的广告又保留正常消息"
description: "打开「设置 → 功能 → 反垃圾过滤」，启用「过滤匹配消息」，在「关键词屏蔽」中添加短语。过滤只影响本机显示，群里的原消息仍然保留。"
heading: "用两条消息测试过滤范围"
steps:
  - "先添加一条有辨识度的广告短语，暂时保持其他过滤规则不变。关键词可能影响本机的其他聊天。"
  - "找一条普通成员发来的匹配消息和一条正常消息做对照。自己发出的消息会跳过聊天记录里的这项过滤。"
  - "若正常内容也被隐藏，先删除过宽的关键词，换成更具体的短语。临时关闭过滤开关，可以对照检查原消息。"
example: "群里同时有「限时抢购骑行服」和「周六骑行集合」，只想隐藏第一条。"
outcome: "添加「限时抢购」比添加「骑行」更准确。先确认广告消失、集合消息仍在，再决定是否增加其他规则。"
question: "明明加了关键词，为什么有些消息还在？"
tip: "核对总开关、整词匹配和白名单。可信发送者或获豁免的管理员也可能跳过过滤。逐项检查，每次只改一项。"
published_on: "2026-12-21"
last_modified_at: "2026-12-21"
---
