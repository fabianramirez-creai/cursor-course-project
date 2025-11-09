variable "aws_region" {
  description = "AWS region to deploy resources in"
  type        = string
}

variable "project_name" {
  description = "Project identifier used for tagging/naming"
  type        = string
}

variable "tags" {
  description = "Additional tags to apply"
  type        = map(string)
  default     = {}
}

variable "vpc_cidr" {
  description = "CIDR block for the VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "availability_zones" {
  description = "List of availability zones"
  type        = list(string)
}

variable "public_subnet_cidrs" {
  description = "CIDR blocks for public subnets"
  type        = list(string)
}

variable "private_app_subnet_cidrs" {
  description = "CIDR blocks for private application subnets"
  type        = list(string)
}

variable "private_db_subnet_cidrs" {
  description = "CIDR blocks for private database subnets"
  type        = list(string)
}

variable "service_port" {
  description = "Port on which the backend service listens"
  type        = number
  default     = 8000
}

variable "backend_image" {
  description = "Container image for backend service"
  type        = string
}

variable "backend_env" {
  description = "Map of backend environment variables"
  type = object({
    DATABASE_URL               = string
    REDIS_URL                  = string
    JWT_SECRET_KEY             = string
    JWT_ALGORITHM              = string
    ACCESS_TOKEN_EXPIRE_MINUTES = number
    BCRYPT_ROUNDS              = number
  })
}

variable "ecs_cpu" {
  description = "CPU units for ECS task"
  type        = number
  default     = 512
}

variable "ecs_memory" {
  description = "Memory for ECS task"
  type        = number
  default     = 1024
}

variable "ecs_desired_count" {
  description = "Desired number of ECS tasks"
  type        = number
  default     = 2
}

variable "ecs_max_capacity" {
  description = "Maximum number of tasks for auto-scaling"
  type        = number
  default     = 4
}

variable "ecs_target_cpu" {
  description = "Target CPU utilization for auto-scaling"
  type        = number
  default     = 60
}

variable "log_retention_in_days" {
  description = "CloudWatch log retention"
  type        = number
  default     = 30
}

variable "acm_certificate_arn" {
  description = "ARN of ACM certificate for HTTPS listener"
  type        = string
}

variable "rds_engine_version" {
  description = "PostgreSQL engine version"
  type        = string
  default     = "14.8"
}

variable "rds_instance_class" {
  description = "Instance class for RDS"
  type        = string
  default     = "db.t4g.medium"
}

variable "rds_allocated_storage" {
  description = "Initial storage for RDS (GB)"
  type        = number
  default     = 20
}

variable "rds_max_allocated_storage" {
  description = "Max storage for autoscaling (GB)"
  type        = number
  default     = 100
}

variable "rds_username" {
  description = "RDS master username"
  type        = string
}

variable "rds_password" {
  description = "RDS master password"
  type        = string
  sensitive   = true
}

variable "rds_database_name" {
  description = "Initial database name"
  type        = string
  default     = "ecommerce"
}

variable "rds_multi_az" {
  description = "Enable multi-AZ RDS deployment"
  type        = bool
  default     = true
}

variable "rds_backup_retention" {
  description = "Backup retention in days"
  type        = number
  default     = 7
}

variable "rds_maintenance_window" {
  description = "Preferred maintenance window"
  type        = string
  default     = "Sun:05:00-Sun:06:00"
}

variable "rds_backup_window" {
  description = "Preferred backup window"
  type        = string
  default     = "03:00-04:00"
}


