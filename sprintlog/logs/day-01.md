# Day 1 --- Sprint Setup and Protecting Application Secrets

## Date and Day

-   **Date:** 3 December 2026
-   **Sprint day:** Day 1

## DAILY WIN

Today I set up the foundation for my 60-day AI engineering sprint and
learned why configuration files and secret management matter in real
software projects. I now understand that protecting API credentials is
part of building an application responsibly, not an optional extra.

## What I built

-   Created the main sprint workspace and its folders for the repository
    audit, daily templates, and daily logs.
-   Created the initial sprint files, including `README.md`,
    `.gitignore`, `ruff.toml`, `.env.example`, and
    `audit/repo-audit.md`.
-   Started documenting my existing GitHub repositories so I can decide
    which ones to keep, improve, or archive.

These are workspace and project-setup files. They help organize the
sprint; they are not themselves the AI application.

## What I learned

### 1. Git and `.gitignore`

I learned that Git tracks changes in a project, while `.gitignore` tells
Git which files and folders it should normally leave untracked.

This is important because some files are generated automatically,
unnecessary to share, or contain private information. For example,
adding `.env` to `.gitignore` helps prevent Git from tracking my local
environment file.

### 2. Environment variables and `.env`

I learned that environment variables let an application read
configuration values without hard-coding them directly into the source
code.

A local `.env` file can hold private configuration such as an API key.
My backend can read that value when it needs to authenticate with an
external service.

The real `.env` file must be kept private and excluded from Git. If a
secret has already been committed or exposed, adding it to `.gitignore`
afterwards does not erase the earlier exposure; the key should be
revoked or rotated.

### 3. `.env.example`

I learned that `.env.example` is a safe template showing which
environment variables a project needs. It should contain placeholder
values, not real credentials.

For example:

``` env
LLM_API_KEY=your-key-here
LLM_MODEL=your-model-name
```

Another developer can use this template to create their own local `.env`
file and supply their own credentials.

### 4. APIs, AI providers, models, and API keys

I learned the difference between these terms:

-   **AI provider:** The company offering access to an AI service.
-   **AI model:** The model that processes the input and generates an
    output.
-   **API:** The interface my application uses to communicate with the
    provider's service.
-   **API key:** A secret credential used to authenticate and authorize
    API requests.

An API key can also be associated with usage limits and billing, so
exposing it can allow someone else to use the account.

### 5. Keeping API keys on the backend

I learned that a private API key should not be placed in frontend code
that is sent to a user's browser.

A safer application flow is:

`Frontend → My backend → AI provider → My backend → Frontend`

The frontend sends the customer's request to my backend. The backend
reads the secret from its environment and makes the authenticated
request to the AI provider. It then returns an appropriate result to the
frontend.

### 6. Ruff and `ruff.toml`

I learned that Ruff is a Python tool for checking code quality and
formatting. The `ruff.toml` file stores project settings for Ruff, such
as the configured line length.

This file configures a development tool; it does not contain the
application's business logic.

## Error I hit and how I fixed it

-   **Error:** No specific coding error was recorded today.
-   **Learning point:** I clarified the difference between storing a
    real API key in a local `.env` file and putting placeholder values
    in `.env.example`.

## Commands/test output

Commands used to create the audit folder and file:

``` bash
mkdir -p audit
touch audit/repo-audit.md
```

No automated application tests were run today.

## Commits and push links

-   **Commit(s):** Not recorded yet.
-   **Repository/branch:** To be filled in after checking Git status.
-   **GitHub link:** Not added yet.

## Explain-back

A `.gitignore` file tells Git which files it should not track. A local
`.env` file stores private configuration values, such as an API key,
while `.env.example` shows the names of the required variables using
fake placeholder values. The backend reads the real key from its
environment and uses it when making a request to an AI provider. The key
must not be exposed in frontend code or a public repository. Ruff is a
separate tool that checks Python code, and `ruff.toml` stores its
settings.

## Quiz score

-   **Score:** 2/2.
-   **What I got right:** I identified `.env` as the place for the real
    local API key, and Ruff as the tool used to check Python code.
-   **What I still need to practise:** Explaining the full
    frontend-to-backend-to-AI-provider request flow independently.

## Post link

Not posted today.
