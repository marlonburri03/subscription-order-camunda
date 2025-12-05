// azure subscription and tenant
variable "subscription_id" {
  description = "Azure Subscription ID"
  type        = string
  default     = "00000000-0000-0000-0000-000000000013"
}

variable "tenant_id" {
  description = "Azure Tenant ID"
  type        = string
  default     = "00000000-0000-0000-0000-000000000016"
}

// service principal configuration
variable "service_principal_name" {
  description = "Name of the Service Principal for CI/CD"
  type        = string
  default     = "camunda-subscription-creator"
}

variable "secret_expiration_date" {
  description = "Expiration date for the Service Principal secret"
  type        = string
  default     = "2026-12-31T23:59:59Z"
}

variable "role_definition_name" {
  description = "Azure RBAC role to assign to the Service Principal"
  type        = string
  default     = "Contributor"
}

// terraform state storage configuration
variable "storage_account_name" {
  description = "Storage account name for Terraform state"
  type        = string
  default     = "sttfstatene01"
}

variable "storage_resource_group" {
  description = "Resource group containing the Terraform state storage"
  type        = string
  default     = "rg-tfstate-prod-ne-01"
}

variable "storage_container_name" {
  description = "Container name for Terraform state"
  type        = string
  default     = "cnt-camunda-dev-ne-01"
}
