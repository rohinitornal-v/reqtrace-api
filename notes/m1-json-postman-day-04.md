# JSON, parameters and Postman (Module 1, Day 4)

## JSON

JSON is the text format APIs use for data.

| Part | Looks like | Example |
| --- | --- | --- |
| Object | `{ }` with named fields | `{"id": 1, "title": "hello"}` |
| List | `[ ]` of items | `[{"id": 1}, {"id": 2}]` |
| Text | In double quotes | `"hello"` |
| Number | No quotes | `1` |
| True or false | No quotes | `true` |
| Nothing | No quotes | `null` |

A requirement written as JSON, in my own words:

```json
{
    "id": 1,
    "title": "User is able to login to their account",
    "quality_attribute": "security",
    "has_tests": false
}

```

## Path and query parameters

| Type | What it does | Example |
| --- | --- | --- |
| Path parameter | Picks one item | `/posts/1` |
| Query parameter | Filters a list | `/posts?userId=1` |

## Postman requests

Collection variable: `base_url` = `https://jsonplaceholder.typicode.com`

| Request | Method and URL | Status |
| --- | --- | --- |
| List posts | | |
| Filter posts | | |
| Read one post | | |
| Create a post | | |
| Delete a post | | |

Exported collection: `postman/reqtrace.json`

## What I learned

- JSON uses `{ }` for an object and `[ ]` for a list. Text takes double quotes, while numbers and `true`/`false` do not.
- Small mistakes matter: a leading zero breaks the JSON, and `"false"` in quotes is text, not a no.
- A path parameter (`/posts/1`) picks one item. A query parameter (`/posts?userId=1`) filters a list.
- Postman saves requests in a collection. `{{base_url}}` lets me change the server address in one place.
- Before committing an export, I should check it: my first one had an empty `base_url` and sample requests.

