# Deployment

The Docker image contains the search index and the embedding model, so the service does not need a separate database.

## Google Cloud Run

The [deploy workflow](../.github/workflows/deploy.yml) runs only when started by hand from the Actions tab. It needs:

- An active Google Cloud project
- A `GCP_SA_KEY` repository secret with a service account key that can deploy to Cloud Run

The project ran on Cloud Run in May 2026. There is no public demo at the moment.
