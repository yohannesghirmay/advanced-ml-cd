output "cluster_name" {
  value = google_container_cluster.cluster.name
}

output "cluster_location" {
  value = google_container_cluster.cluster.location
}

output "artifact_registry_repository" {
  value = google_artifact_registry_repository.images.name
}