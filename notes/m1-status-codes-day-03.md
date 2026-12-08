# Status codes and headers (Module 1, Day 3)

## Status code classes

| Class | Meaning |
| --- | --- |
| `2xx` | Success |
| `3xx` | Redirect |
| `4xx` | The client's mistake |
| `5xx` | The server's failure |

`401` means not logged in. `403` means logged in, or known, but not allowed.

## Headers

| Header | What it tells | My example |
| --- | --- | --- |
| Content-Type | The format of the body | `application/json; charset=utf-8` |
| Location | The address of a newly created item | `https://jsonplaceholder.typicode.com/posts/101` |
| Cache-Control | Whether the reply can be reused | `max-age=43200` |
| Authorization | Who is making the request | `Bearer <token>` |

## Script: [status_probe.py](../scripts/status_probe.py)

Output:

```text
200 Success Ok
201 Success Created
204 Success No Content
401 Client Error Login first
403 Client Error Not Allowed
404 Client Error Not Found
409 Client Error Already Exists
422 Client Error Invalid Content
500 Server Error Server Broke
```

## ReqTrace situations and status codes

| Situation | Status code | Why |
| --- | --- | --- |
| A requirement is created | `201` | A new item now exists |
| The requirement id does not exist | `404` | No requirement has that id |
| The same link is sent twice | `409` | The link already exists |
| The input is invalid | `422` | The server can't accept what was sent |
| The caller has not logged in | `401` | The server doesn't know who is asking |

## What I learned

- The first digit shows the class: `2xx` worked, `4xx` the client needs to fix the request, `5xx` the server failed.
- `401` asks "who are you?", while `403` means "I know you, but no".
- `404` means the item does not exist. `204` means success with no body.
- `409` means the request clashes with what already exists, such as a duplicate link.
- Headers describe the message: its format, a new item's address, caching and who is asking.
- With `requests` I can call an API from Python and read `status_code`. A `timeout` stops it waiting forever.
