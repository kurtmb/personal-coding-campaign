# What is a server?

A **server** is a program that waits for requests and sends back responses. A
**web server** does this over the web: a browser asks for a page or some data, and
the server replies.

When you run the Japanese app, you start a small web server on your **own
computer**. That's what `http://127.0.0.1:8000` means:
- `127.0.0.1` (a.k.a. `localhost`) = "this computer".
- `8000` = the "door" (port) the server is listening on.

So the app isn't on the internet — it's running locally, just for you.

## Why this matters
Almost every web app is a browser talking to a server. Seeing both halves on your
own machine demystifies how the web works.

## See it in this repo
`apps/japanese_conversation/app/main.py` defines the server and its endpoints
(like `/api/health`). `scripts/run_japanese_app.py` starts it.
