---
layout: "product"
nav_exclude: true
lang: "en"
permalink: "/guides/telegram-export-chat-history/"
view: "export"
kind: "guide"
title: "Export Telegram chat history by date, with or without photos"
short: "Export chat history"
search_terms: "Telegram export chat history how to export Telegram messages for a specific date range"
description: "Choose dates in the Navo 4.3.4 preview to save text as TXT or include photos in a ZIP. The Android 4.3.3 APK has no chat export menu."
heading: "Choose the date range and limit each attachment"
steps:
  - "Return to the full chat and open Export chat history from the top menu. The range includes both the start and end dates in your local time."
  - "Turn media off for text only. For pictures, expand the media list, keep just photos and choose a maximum file size. The limit applies to each item."
  - "Start the export, stay in the same account and chat, then choose a destination. Open history.txt in the ZIP to check the messages. UTC timestamps can fall on a different date locally."
example: "To collect event photos from June 1 through June 3, select photos and set a 10 MB limit. An eligible 8 MB photo fits. A 12 MB photo is skipped."
question: "Why is the export option missing or the file incomplete?"
tip: "Secret chats and chats with content protection cannot be exported. Self-destructing, protected and unsavable messages are skipped. Check the type and size filters for missing attachments."
published_on: "2026-12-21"
last_modified_at: "2026-12-23"
check: "A message sent at 00:30 on 1 June in UTC+8 belongs to 1 June locally. In history.txt, look for 16:30 on 31 May. The Z marks UTC."
---
