
provider "google" {
  project = var.project_id
  region  = var.region
}

resource "google_artifact_registry_repository" "images" {
  location      = var.region
  repository_id = "advanced-ml-cd"
  description   = "Advanced ML Docker images"
  format        = "DOCKER"
}

resource "google_container_cluster" "cluster" {
  name     = var.cluster_name
  location = var.region

  enable_autopilot = true

  deletion_protection = false
}
