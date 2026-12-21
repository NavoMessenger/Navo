---
layout: "product"
nav_exclude: true
lang: "zh-CN"
permalink: "/zh-CN/guides/telegram-translation-not-working/"
view: "fix"
kind: "guide"
title: "Telegram 群消息不自动翻译怎么办？"
short: "翻译故障排查"
description: "在 Navo 里，如果只有部分消息没翻译，先看原文语言和长度。如果整个群都没有译文，先检查这个群的翻译开关。"
heading: "判断哪一步出了问题"
steps:
  - "目标语言是中文时，先在普通群里找其他成员发来的一整句英语。汉字占比较高的日文、自己的消息、系统提示和「OK」这样的短回复可能会跳过。"
  - "进入「设置 → 翻译」，确认已开启消息翻译，检查目标语言和排除的语言列表。"
  - "打开群菜单中的「翻译」，检查聊天自动翻译。再到另一个已开启翻译的群，找同一种语言的新句子对照。"
question: "为什么秘密聊天没有翻译入口？"
tip: "Navo 在秘密聊天中不显示翻译菜单。可在普通会话中用不含隐私的句子测试，无需转发秘密聊天的内容。"
last_modified_at: "2026-12-21"
check: "让同一个人新发两条消息。若只有「OK」保留原文，先看短句规则。两条都没有译文时，再查会话开关和排除语言。"
published_on: "2026-12-21"
---
