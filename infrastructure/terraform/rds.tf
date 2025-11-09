resource "aws_db_subnet_group" "main" {
  name       = "${local.project_name}-db-subnet-group"
  subnet_ids = aws_subnet.private_db[*].id

  tags = merge(local.tags, {
    Name = "${local.project_name}-db-subnet-group"
  })
}

resource "aws_db_parameter_group" "postgres" {
  name        = "${local.project_name}-postgres-params"
  family      = "postgres14"
  description = "Custom parameter group for ecommerce RDS"

  tags = local.tags
}

resource "aws_kms_key" "rds" {
  description             = "KMS key for ${local.project_name} RDS encryption"
  deletion_window_in_days = 7

  tags = local.tags
}

resource "aws_db_instance" "postgres" {
  identifier              = "${local.project_name}-db"
  engine                  = "postgres"
  engine_version          = var.rds_engine_version
  instance_class          = var.rds_instance_class
  allocated_storage       = var.rds_allocated_storage
  max_allocated_storage   = var.rds_max_allocated_storage
  storage_encrypted       = true
  kms_key_id              = aws_kms_key.rds.arn
  username                = var.rds_username
  password                = var.rds_password
  db_name                 = var.rds_database_name
  port                    = 5432
  multi_az                = var.rds_multi_az
  publicly_accessible     = false
  backup_retention_period = var.rds_backup_retention
  delete_automated_backups = true
  deletion_protection     = true
  auto_minor_version_upgrade = true
  performance_insights_enabled = true

  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.rds.id]
  parameter_group_name   = aws_db_parameter_group.postgres.name

  maintenance_window = var.rds_maintenance_window
  backup_window      = var.rds_backup_window

  tags = local.tags
}


