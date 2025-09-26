variable "region" {
  description = "Région AWS (ex: eu-west-3)"
  type        = string
}

variable "profile" {
  description = "Profil AWS CLI (optionnel)"
  type        = string
  default     = "default"
}

variable "cluster_name" {
  description = "Nom du cluster Kubernetes"
  type        = string
}

variable "db_name" {
  description = "Nom de la base PostgreSQL"
  type        = string
}

variable "db_user" {
  description = "Utilisateur PostgreSQL"
  type        = string
}

variable "db_password" {
  description = "Mot de passe PostgreSQL"
  type        = string
  sensitive   = true
}
