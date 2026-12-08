# Project setup (Module 1, Day 1)

December 2, 2026 · API fundamentals

## What I did

1. Created the public GitHub repo `reqtrace-api` with a README and a Python `.gitignore`.
2. Chose my existing `Projects` folder as the location for the project.
3. Found that my home folder was accidentally a Git repo. Cloning inside `Projects` gave ReqTrace its own separate repo.
4. Cloned the repo to my Mac with `git clone`.
5. Created a virtual environment (`venv`) and two folders, `notes` and `scripts`.
6. Checked the folder contents with `ls`.
7. Tried `code .`, which failed because the VS Code command was not installed in Terminal.
8. Activated the virtual environment and installed `fastapi`, `uvicorn` and `pytest`.
9. Saved the package versions with `pip freeze > requirements.txt`.
10. Committed and pushed `requirements.txt`.
11. Added my local study workbook to `.gitignore`.
12. Made my first API calls with `curl` against JSONPlaceholder.

## curl calls

### Read one post

**What it does:** sends a `GET` request for the single post with id 1. `1` is a path parameter. `-i` shows the status line and headers above the body. `GET` only reads, so nothing changes on the server.

```bash
curl -i "https://jsonplaceholder.typicode.com/posts/1"
```

**Result**

- Status: `200`
- Content type: `application/json; charset=utf-8`
- Body: one object `{ }` with `userId` 1, `id` 1, a `title` and a `body`.
- Caching: `cache-control: max-age=43200` allows reuse for 12 hours. `cf-cache-status: HIT` shows the reply came from Cloudflare's cache.

### Filter a list

**What it does:** sends a `GET` request for the list of posts, narrowed by two query parameters. `userId=1` keeps only that user's posts and `_limit=2` returns at most 2. The quotes stop the shell from treating `?` and `&` as special characters.

```bash
curl -i "https://jsonplaceholder.typicode.com/posts?userId=1&_limit=2"
```

**Result**

- Status: `200`
- Content type: `application/json; charset=utf-8`
- Body: a list `[ ]` of 2 posts (ids 1 and 2), both with `userId` 1.
- `x-total-count: 10` shows that 10 posts match `userId=1`, while `_limit=2` returned only 2.

### Create a post

**What it does:** sends a `POST` request to create a new post. `-X POST` sets the method, `-H` adds a header saying the body is JSON, and `-d` supplies the body. The `\` at the end of a line continues the command on the next one.

```bash
curl -i -X POST https://jsonplaceholder.typicode.com/posts \
  -H "Content-Type: application/json" \
  -d '{"title":"hello","body":"my first POST","userId":1}'
```

**Result**

- Status: `201` (created)
- `location` header: `https://jsonplaceholder.typicode.com/posts/101`, the address of the new post.
- Body: the data I sent, plus a new `id` of 101. JSONPlaceholder does not really save it.
- Caching: `cache-control: no-cache`.

### Ask for a post that does not exist

**What it does:** sends a `GET` request for post 9999, which is not there, to see how the API reports a missing resource.

```bash
curl -i https://jsonplaceholder.typicode.com/posts/9999
```

**Result**

- Status: `404` (not found)
- Body: an empty object `{}`.
