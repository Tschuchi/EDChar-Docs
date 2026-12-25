# Environments and CI/CD

## Environments

| Environment | App | API | Fed from |
|---|---|---|---|
| Build (test) | https://build.edchar.schuchi.eu | https://build.edchar.schuchi.eu/api/ | branch `develop` |
| Live | https://edchar.schuchi.eu | https://edchar.schuchi.eu/api/ | branch `main` |

Both environments run on the same web hosting, each with its own folder, its own database and its own configuration file. The configuration file holds the database credentials and the key used to encrypt the AI keys. It is not part of any repository. The API reads it from a folder outside the web root, with the old location inside the API folder as a fallback (see [ADR 0015](../adr/0015-securing-the-web-root.md)).

The app finds its API through a build parameter (`BASE_URL`). Without it, the app uses the live API.

Both environments answer only over HTTPS; calls over http are redirected (see [Authentication and ownership](security.md#https)).

## Pipelines

Both repositories use GitHub Actions. Every push to `develop` or `main` starts a run. Deployment copies the files to the server.

### Frontend

```mermaid
flowchart LR
    P[push] --> Q[Quality gate<br/>API models up to date<br/>flutter analyze<br/>flutter test]
    Q -- develop --> B1[Build web app<br/>build parameters, build.json] --> U1[Upload to build]
    Q -- main --> B2[Build web app<br/>build parameters, build.json] --> U2[Upload to live]
```

- The quality gate runs on the CI runner. It first checks that the API models generated from the OpenAPI spec match the app's copy of the spec (see [ADR 0016](../adr/0016-openapi-contract.md)). The tests run in a browser, because parts of the app use browser functions.
- The build writes a build ID into the app and into a file `build.json` next to it (see [Versions and build ID](versioning.md)).
- Only the build output is uploaded, no source or developer files.
- Runs per branch wait for each other, so an older run never overwrites a newer state.
- The upload is repeated up to five times if the connection to the server fails, with growing pauses of 30, 60, 120 and 180 seconds (ticket 310).

### Backend

```mermaid
flowchart TB
    P[push] --> L[PHP syntax check<br/>no BOM in PHP files<br/>OpenAPI spec check]
    L --> S[PDF smoke test]
    S --> D1[Deploy to build]
    D1 --> R[Reset test data] --> T[API test suite<br/>against build]
    T -- main and green --> D2[Deploy to live]
```

- **Lint:** every PHP file is checked for syntax errors, for outdated syntax and for a byte order mark, which would corrupt the JSON responses. A further step checks that the OpenAPI spec is valid and its bundled file up to date, and runs a self-test of the schema check. The syntax check uses the same PHP version as the servers. A small test makes sure that PHP warnings never end up in an API response (ticket 344). The Questor rules and the import of the Questor texts have their own tests, which run without a server (tickets 345 and 346).
- **PDF smoke test:** the PDF generator runs once with a fixed test character.
- **Deploy to build:** also on a push to `main`, so the exact state that goes live is tested first.
- **API test suite:** resets the test data on build, then runs 3,447 checks (**observed** by the backend instance in the run of 2026-12-23, the last code change before v2.6.0). Every response and every request of the suite is also checked against the spec. Credentials and test IDs come from GitHub secrets.
- **Live lock:** the deploy to live only runs on `main` and only if the suite is green. There is no bypass (see [ADR 0008](../adr/0008-api-tests-after-every-deploy.md)).
- **No overlap:** all runs share one queue for the build server.
- **Retries:** upload and SSH steps are repeated up to five times if the connection to the server fails, with growing pauses of 30, 60, 120 and 180 seconds (ticket 310).
- **Not uploaded:** tests, documentation, the API contract, the OpenAPI spec, CLAUDE.md, workflow files and the test data reset script (live only).

## Going live

A merge to `main` happens only during a GoLive, in a fixed order: backend first, then frontend. See [GoLive](../showcase/golive.md).
