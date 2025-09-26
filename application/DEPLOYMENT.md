# Déploiement sécurisé Task Manager API

## Prérequis

- Docker
- Helm 3
- Terraform
- Accès à un cloud (AWS, GCP, Azure)
- Cert-manager installé sur le cluster K8s

## 1. Provisionner l'infrastructure (Terraform)

1. Configurez vos variables dans `terraform/variables.tf` ou via un fichier `terraform.tfvars`.
2. Initialisez Terraform :
   ```sh
   cd terraform
   terraform init
   terraform plan -out plan.tfplan
   terraform apply plan.tfplan
   ```
3. Récupérez les outputs : kubeconfig et URL PostgreSQL.

## 2. Construire et pousser l'image Docker

1. Construisez l'image :
   ```sh
   docker build -t <votre-registry>/taskmanager:latest ../application
   ```
2. Poussez l'image sur votre registry :
   ```sh
   docker push <votre-registry>/taskmanager:latest
   ```

## 3. Déployer avec Helm

1. Modifiez `helm/taskmanager/values.yaml` :
   - `image.repository`, `image.tag`
   - `database.url` (utilisez l'output Terraform)
   - `ingress.hosts`, `ingress.tls.secretName`
2. Installez le chart :
   ```sh
   helm upgrade --install taskmanager ./helm/taskmanager --namespace taskmanager --create-namespace
   ```

## 4. Sécurité

- HTTPS obligatoire (Ingress + cert-manager)
- Authentification JWT sur toutes les routes
- Pas de persistance locale
- Variables sensibles via Secret K8s
- Rate limiting et probes activés

## 5. Monitoring & Logs

- Ajoutez Prometheus/Grafana pour la supervision
- Centralisez les logs (ex : Loki, ELK)

## 6. CI/CD

- Utilisez GitHub Actions, GitLab CI ou autre pour automatiser build, test, push, déploiement Helm

---

Pour toute question, consultez la documentation officielle FastAPI, Helm, Terraform et votre cloud provider.
