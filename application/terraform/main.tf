# Exemple pour AWS EKS et RDS PostgreSQL
module "k8s" {
  source     = "terraform-aws-modules/eks/aws"
  name       = var.cluster_name
  subnet_ids = ["<subnet-ids>"]
  vpc_id     = "<vpc-id>"
  # ...autres paramètres nécessaires...
}

module "db" {
  source              = "terraform-aws-modules/rds/aws"
  engine              = "postgres"
  engine_version      = "15"
  instance_class      = "db.t3.micro"
  allocated_storage   = 20
  identifier          = var.db_name
  db_name             = var.db_name
  username            = var.db_user
  password            = var.db_password
  publicly_accessible = true
  # ...autres paramètres nécessaires...
}
