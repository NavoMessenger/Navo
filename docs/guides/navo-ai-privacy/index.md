---
layout: "product"
nav_exclude: true
lang: "en"
permalink: "/guides/navo-ai-privacy/"
view: "privacy"
kind: "guide"
title: "Which Telegram messages does Navo share with AI providers?"
short: "AI and chat privacy"
search_terms: "Navo AI privacy which messages does Navo send to an AI provider for a summary"
description: "Navo’s AI assistant is off by default. When enabled, briefings and replies can send excerpts to the configured provider. Translation has separate settings."
heading: "Check what each feature sends and how to turn it off"
steps:
  - "Briefings and summaries can include unread or selected messages, the chat title, time range and instructions. Check the endpoint or disable AI under Settings → AI assistant. The 4.3.4 development build points to NVIDIA by default. Older versions may use Ollama. A custom endpoint determines who receives those requests."
  - "Smart replies can send the incoming message, sender, recent context, tone instructions and matching knowledge base excerpts to the same service. Set private chat replies to Off to stop processing them."
  - "Review the translation provider separately. Telegram or an online service may receive the text being translated. Choose on-device translation where available, or turn off automatic translation and the translation feature."
example: "To read a group in another language without generating replies in private chats, leave AI off and choose a translation provider. Try a sentence with no personal details first."
question: "Does switching to suggestions or turning AI off erase past requests?"
tip: "No. Suggestions still require a request to create a draft. Disabling AI stops future requests. Check your provider’s policy for retention and deletion of earlier submissions."
published_on: "2026-12-21"
last_modified_at: "2026-12-21"
---
