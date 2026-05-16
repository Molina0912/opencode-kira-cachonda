---
name: devops-automation
description: Build reproducible CI/CD, containers, IaC. Produces GitHub Actions / GitLab CI workflows, multi-stage Dockerfiles, Helm charts, Terraform modules. Every artifact ships with an SBOM and Sigstore signature. Use when a project needs to be deployable.
triggers:
  - "ci pipeline"
  - "containerize"
  - "deploy"
  - "docker"
  - "kubernetes"
  - "terraform"
---

# devops-automation

## Standards

- Containers: non-root, read-only FS, dropped caps, distroless base.
- CI: pinned action SHAs, secrets via OIDC, no `@latest`.
- IaC: `terraform fmt` + `tflint` must pass.
- Supply chain: CycloneDX SBOM + Sigstore signing on every release.

## Output

For any project, this skill produces:

- `Dockerfile` + `.dockerignore`
- `docker-compose.yml` (dev only)
- `.github/workflows/ci.yml` and `release.yml`
- `Makefile` with `verify`, `test`, `build`, `release`
- `docs/devops.md` runbook
