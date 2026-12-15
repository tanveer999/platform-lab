# HTTP redirects

Prerequisite for [Design 1: URL shortener](../designs/README.md#design-1-url-shortener).

## What it is

A redirect is a normal HTTP response with a **3xx status code** and a **`Location` header**. The
*client* makes the second request to the new URL; the server never proxies the content.

```
GET /aZ3k9              →  301 Moved Permanently
Host: sho.rt               Location: https://example.com/very/long/path
```

## Why it matters for a URL shortener

The redirect is the product. The status code decides whether browsers and CDNs cache it, and that
changes analytics, edit/delete and server load.

## How it works

| Code | Meaning | Cached by default? | Method on follow-up |
|---|---|---|---|
| 301 | Moved permanently | Yes | May change POST to GET |
| 302 | Found (temporary) | No, unless `Cache-Control`/`Expires` | May change POST to GET |
| 303 | See other | No | Always GET |
| 307 | Temporary | No | Preserved |
| 308 | Permanent | Yes | Preserved |

"Method on follow-up" = the HTTP verb the client uses for the second request. For a shortener, users
click links (GET), so the real choice is **301 vs 302**.

## Worked example: one user clicks the same link 5 times

- **301:** 1 request reaches the server (typically; per browser/device). The other 4 come from the
  browser cache, so the server never sees them.
- **302:** 5 requests reach the server.

## Real example: bit.ly

`curl -sSIL https://bit.ly/4` (`-I` headers only, `-L` follow redirects, `-sS` quiet but show errors).
Output trimmed to the headers that matter:

```
HTTP/2 301                                   ← hop 1: bit.ly, the shortener
cache-control: private, max-age=90
location: http://virtual4now.com/
set-cookie: _bit=...; Domain=bit.ly; Expires=...
via: 1.1 google

HTTP/1.1 301 Moved Permanently               ← hop 2: the target site, http → https
Location: https://virtual4now.com/

HTTP/2 200                                   ← hop 3: the actual page
```

What it shows:
- **bit.ly uses 301, but with `Cache-Control: private, max-age=90`.** That's the middle path: the
  browser may reuse the redirect for only 90 s, so analytics and takedown stay accurate after that.
  `private` means only the user's browser may cache it, not shared caches like CDNs or proxies.
- **Each hop is a separate request** the client makes. bit.ly only answers hop 1; hops 2 and 3 never
  touch it.
- **Hop 2 isn't bit.ly's redirect.** The link's target was `http://`, and that site redirects to
  `https://` itself. A chain like this adds a round trip (and possibly a DNS lookup) per hop.
  The HTTP/1.1 → HTTP/2 change is a side effect, not the redirect's purpose: HTTP/2 is negotiated
  during the TLS handshake (ALPN), so plain `http://` falls back to HTTP/1.1.
- **`set-cookie`** lets bit.ly recognise a returning browser for its click analytics.
- **`via: 1.1 google`** means the response passed through a proxy or load balancer in front of bit.ly's
  `nginx` servers.

## Decision for the URL shortener

I'd pick **302** so every click reaches the server (accurate analytics) and I can update or disable a
link immediately. The cost is more load, which I'd offset with a server-side cache. 301 only fits if
the target is fixed and I don't need stats or takedown.

What 301 loses:
- Cached hits never reach the server, so click counts are wrong.
- A disabled or changed link still sends cached clients to the old target, because the server is never
  asked, and I can't invalidate a user's browser cache.

Middle path: a short `Cache-Control: max-age=N` bounds how long a client keeps the redirect.

## CDN caching has the same problem

Flow: user → CDN → shortener, then the user's browser follows the redirect to the target. If the CDN
caches the redirect, it answers itself and the shortener never sees the request, so click counts are
missed. The difference from a browser cache: a CDN cache can be purged.

## Common mistakes

- Thinking the server forwards the content. The client makes the second request.
- Saying "301 is faster" without naming what's lost (analytics, edit, delete).
- Forgetting a browser's cached 301 can't be revoked.
- Redirect loops (A → B → A); browsers give up after about 20 hops.

## Drills

1. What's the difference between 301 and 302 for browsers and caches? Which would you pick, and what do
   you lose?
   - Answer: see [Decision for the URL shortener](#decision-for-the-url-shortener) and the table in
     "How it works". Cover them and answer from memory.
2. A user clicks the same short link 5 times. How many requests reach the server under 301? Under 302?
   - **301: 1** (typically; per browser/device), the other 4 come from the browser cache.
   - **302: 5**, since nothing is cached without `Cache-Control`/`Expires`.
3. Abuse must disable a link now. Why is that hard if you shipped 301?
   - Browsers that cached the 301 never ask the server again, so they keep going to the old target and
     never see the "disabled" state. The server can't invalidate a user's browser cache.
4. Why can't a CDN cache the redirect if you want accurate click counts?
   - Flow is user → CDN → shortener. A cached redirect is answered by the CDN, so the shortener never
     sees the request and the click isn't counted. (Unlike a browser cache, a CDN cache can be purged.)
5. What does `max-age` on a redirect buy you, and what does it cost?
   - **Buys:** fewer requests to the server, and a bounded staleness window: after at most N seconds
     clients ask again, so a disable or edit takes effect within N seconds.
   - **Costs:** within the window, clicks served from cache aren't counted, and edits/disables aren't
     instant.
