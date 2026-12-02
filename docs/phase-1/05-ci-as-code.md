# Exercise 5: CI/CD as code

**Goal:** replace "Jenkins configured in the UI with Bash" with pipelines that live in the repo, are reviewed and reusable.
**Time:** Part A ~1 week in the lab. Parts B and C are done **at work**, in work hours.

## Part A: GitHub Actions (for this repo)

Create `.github/workflows/ci.yml` **yourself**:
- [ ] Triggers: `pull_request` and `push` to `main`
- [ ] Jobs: `lint` (ruff + shellcheck) → `test` (pytest + coverage) on Python 3.11 and 3.12 (a matrix)
- [ ] Cache pip dependencies
- [ ] Pin actions to a version (and learn why people pin to a commit SHA)
- [ ] Add a `build` job that builds a Docker image of the TLS checker (needs a `Dockerfile`, which you write) and scans it with **Trivy**
- [ ] Make the checks required on `main` (connects to exercise 4)

## Part B: GitLab CI template (for work)

Create `ci/python-service.gitlab-ci.yml`, a **reusable template** with stages `lint → test → build → scan → deploy`:
- [ ] Hidden jobs (`.lint-template`) + `extends:`
- [ ] Variables that consuming projects can override
- [ ] `rules:` so deploy only runs on the default branch
- [ ] Use it from a real project at work with `include:`

## Part C: Jenkinsfile (at work)

- [ ] Pick one real Jenkins UI job at work and convert it to a declarative `Jenkinsfile` (stages, `environment`, `post { failure { ... } }`, credentials binding)
- [ ] Write the before/after in the notes. This is a good interview story.

## Concepts

- Pipeline vs stage vs job vs step in each tool
- Artifacts vs cache
- Secrets in CI: never echo them; prefer OIDC to AWS over static keys (`aws-actions/configure-aws-credentials` with `role-to-assume`)

## Notes / what I learned
