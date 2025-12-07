// azure subscription and tenant
variable "subscription_id" {
  description = "Azure Subscription ID"
  type        = string
  default     = "00000000-0000-0000-0000-000000000013"
}

variable "tenant_id" {
  description = "Azure Tenant ID"
  type        = string
  default     = "00000000-0000-0000-0000-000000000011"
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

// resource group configuration (for reference)
variable "resource_group_name" {
  description = "Name of the resource group (for reference/tagging)"
  type        = string
  default     = "rg-camunda-dev-ne-01"
}

variable "location" {
  description = "Azure region"
  type        = string
  default     = "northeurope"
}

// terraform state storage account ID
variable "tfstate_storage_account_id" {
  description = "Resource ID of the Storage Account containing Terraform state files"
  type        = string
  default     = "/subscriptions/00000000-0000-0000-0000-000000000013/resourceGroups/rg-tfstate-prod-ne-01/providers/Microsoft.Storage/storageAccounts/sttfstatene01"
}

// target subscription for resource deployment
variable "target_subscription_id" {
  description = "Target subscription ID where resources will be deployed (Camunda-Dev)"
  type        = string
  default     = "00000000-0000-0000-0000-000000000012"
}

variable "acr_resource_id" {
  description = "Resource ID of the Azure Container Registry for AcrPush role assignment"
  type        = string
  default     = "/subscriptions/00000000-0000-0000-0000-000000000012/resourceGroups/rg-camunda-dev-ne-01/providers/Microsoft.ContainerRegistry/registries/acrCamundaDev01"
}
