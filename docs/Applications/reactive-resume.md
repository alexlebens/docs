---
title: Reactive Resume
description: >-
    A free and open-source resume builder that simplifies the process of creating, updating, and sharing your resume.
icon: material/file-account
---

<h1 align="center">Reactive Resume</h1>

<figure markdown="span">
  ![Reactive Resume](../images/logos/reactive-resume.webp#only-light){ width="300" loading=lazy .no-image-shadow }
  ![Reactive Resume](../images/logos/reactive-resume-dark.webp#only-dark){ width="300" loading=lazy .no-image-shadow }
  <figcaption>A free and open-source resume builder that simplifies the process of creating, updating, and sharing your resume.</figcaption>
</figure>

<div align="center">
  <a href="https://resume.alexlebens.dev" class="md-button md-button--app">Resume</a>
</div>

</br>

## Notes

Self-hosted resume builder used to create, manage, and export tailored resumes.

Integrates with [PostgreSQL](./cloudnative-pg.md) for data storage, [Valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey) for caching, and [Garage](./garage-operator.md) S3 for storing rendered PDF exports and uploads.

I want to explore options about automating some of this. Right now I keep data in my blog for career, but I would like a single source of truth for some of this.

## Sources

- **Version:** `v5.3.0`
- **Chart Source:** [Link](https://gitea.alexlebens.dev/alexlebens/infrastructure/src/branch/main/clusters/cl01tl/helm/reactive-resume)
- **App Sources:**
    - [github.com/amruthpillai/reactive-resume](https://github.com/amruthpillai/reactive-resume)
    - [hub.docker.com/r/amruthpillai/reactive-resume](https://hub.docker.com/r/amruthpillai/reactive-resume)
    - [github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template](https://github.com/bjw-s-labs/helm-charts/tree/main/charts/other/app-template)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/valkey)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/postgres-cluster)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/garage-bucket)
    - [gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers](https://gitea.alexlebens.dev/alexlebens/helm-charts/src/branch/main/charts/common-helpers)
