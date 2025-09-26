output "kubeconfig" {
  description = "Kubeconfig du cluster Kubernetes"
  value       = module.k8s.kubeconfig
}

output "db_url" {
  description = "URL de connexion PostgreSQL"
  value       = module.db.connection_url
}
