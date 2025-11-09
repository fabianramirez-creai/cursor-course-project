# Terraform: AWS E-commerce Infrastructure

This configuration provisions a production-ready environment for the e-commerce platform using AWS managed services.

## Components

- **VPC** with public and private subnets (app + database tiers), NAT gateways, and routing tables.
- **Security groups** restricting ingress to the ALB, ECS tasks, and RDS instance.
- **Application Load Balancer** (HTTPS with ACM certificate) forwarding traffic to ECS.
- **ECS Fargate** cluster, task definition, service and auto-scaling policies.
- **CloudWatch Logs** for container logging.
- **RDS PostgreSQL** instance with encryption, multi-AZ, custom parameter group.
- **KMS** key for database encryption at rest.

## Usage

1. Populate a `terraform.tfvars` file with project-specific values:

```hcl
aws_region                 = "us-east-1"
project_name               = "cursor-ecommerce"
availability_zones         = ["us-east-1a", "us-east-1b"]
public_subnet_cidrs        = ["10.0.0.0/24", "10.0.1.0/24"]
private_app_subnet_cidrs   = ["10.0.10.0/24", "10.0.11.0/24"]
private_db_subnet_cidrs    = ["10.0.20.0/24", "10.0.21.0/24"]
backend_image              = "ghcr.io/your-org/ecommerce-backend:latest"
acm_certificate_arn        = "arn:aws:acm:us-east-1:123456789012:certificate/..."
rds_username               = "ecommerce"
rds_password               = "change-me"
backend_env = {
  DATABASE_URL                = "postgresql+psycopg://..."
  REDIS_URL                   = "redis://..."
  JWT_SECRET_KEY              = "super-secret"
  JWT_ALGORITHM               = "HS256"
  ACCESS_TOKEN_EXPIRE_MINUTES = 60
  BCRYPT_ROUNDS               = 12
}
```

2. Initialize and apply:

```bash
terraform init
terraform plan
terraform apply
```

## Notes

- The ACM certificate must exist in the target region before applying.
- Set `rds_multi_az = false` if deploying to a single AZ for non-production environments.
- Security groups allow ingress only from the load balancer and ECS tasks respectively; adjust if additional access (e.g., bastion hosts) is required.
- Destroy operations are protected by RDS deletion protection. Disable it via `terraform apply -var rds_multi_az=false -var rds_backup_retention=1` and set `deletion_protection = false` manually if teardown is needed.


