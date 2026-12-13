variable "project_id" {
  description = "Google Cloud project ID"
  type        = string
}

variable "region" {
  description = "Google Cloud region"
  type        = string
  default     = "northamerica-northeast1"
}

variable "cluster_name" {
  description = "GKE cluster name"
  type        = string
  default     = "advanced-ml-cd"
}