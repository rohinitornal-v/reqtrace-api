# HTTP methods (Module 1, Day 2)

## ReqTrace endpoints

- **Safe:** the request changes nothing on the server.
- **Idempotent:** repeating the request leaves the same result.

| Endpoint | Purpose | Safe | Idempotent |
| --- | --- | --- | --- |
| `POST /requirements` | Create a requirement | N | N |
| `GET /requirements` | List requirements | Y | Y |
| `GET /requirements/{id}` | Read one requirement | Y | Y |
| `DELETE /requirements/{id}` | Remove a requirement | N | Y |
| `POST /tests` | Create a test case | N | N |
| `POST /links` | Link a requirement to a test | N | N |
| `GET /coverage` | Report untested requirements | Y | Y |

## Why could sending `POST /links` twice be a problem?

When `POST /links` is sent the first time, the requirement id and test case id are stored. If the server saves whatever it receives, the second request stores the same pair again. Reading requirement 1 would show test 5 listed twice, as if two tests check it when there's only one. Test counts would be wrong too.

The second request clashes with what already exists, so the server should keep the first link and not save another.

| Request | Server response | Links stored |
| --- | --- | --- |
| First POST /links (requirement 1, test 5) | `201 Created` | 1 |
| Same request again | `409 Conflict` | still 1 |

## curl calls

### PUT (replace the whole post)

```bash
curl -i -X PUT https://jsonplaceholder.typicode.com/posts/1 -H "Content-Type: application/json" -d '{"id":1,"title":"replaced","body":"new body","userId":1}'
```

- What it does: replaces post 1 with the complete set of fields I send.
- Status: `200`
- Body: `{"id": 1, "title": "replaced", "body": "new body", "userId": 1}`

### PATCH (change only the title)

```bash
curl -i -X PATCH https://jsonplaceholder.typicode.com/posts/1 -H "Content-Type: application/json" -d '{"title":"only the title changed"}'
```

- What it does: changes only the fields I send, here the title.
- Status: `200`
- Body: the whole post. `title` is now "only the title changed", while `userId`, `id` and `body` keep their original values.

### DELETE (remove the post)

```bash
curl -i -X DELETE https://jsonplaceholder.typicode.com/posts/1
```

- What it does: asks the server to remove post 1.
- Status: `200`
- Body: `{}`
- ReqTrace plans to return `204` (success with no body) for its delete.

JSONPlaceholder only pretends to make these changes, so the real post stays as it was.

### GET and POST

See the [Day 1 notes](m1-day-01.md).
