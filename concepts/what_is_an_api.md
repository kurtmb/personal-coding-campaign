# What is an API?

An **API** (Application Programming Interface) is a way for one program to ask
another program for something, using a well-defined set of requests.

A restaurant analogy: you (one program) give your order to a waiter (the API), who
takes it to the kitchen (another program/service) and brings back your food (the
response). You don't need to know how the kitchen works — just how to order.

When our app talks to OpenAI, it sends a **request** ("here's the conversation so
far, what should the tutor say next?") and gets a **response** back.

## Why this matters
APIs let your small app use powerful services (like a language model) that you
could never build yourself. You just need a key and the right request.

## See it in this repo
`apps/japanese_conversation/app/conversation.py` builds a request and sends it to
the OpenAI API, then reads the response.
