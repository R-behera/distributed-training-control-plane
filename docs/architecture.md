# Architecture

## Product framing

- Industry: distributed ml systems
- Core problem: Training infrastructure teams need a control plane for distributed job orchestration, failure visibility, and cluster-level training health.
- Upstream source: meta-pytorch/monarch

## Stack

- FastAPI service for manifest and signal endpoints
- 3D static landing page for GitHub Pages in `docs/`
- Docker and Compose for local packaging
- GitHub Actions smoke workflow
