// azure subscription and tenant
variable "subscription_id" {
  description = "Azure Subscription ID"
  type        = string
}

variable "tenant_id" {
  description = "Azure Tenant ID"
  type        = string
}

// service principal configuration
variable "service_principal_name" {
  description = "Name of the Service Principal for CI/CD"
  type        = string
}

variable "secret_expiration_date" {
  description = "Expiration date for the Service Principal secret"
  type        = string
}

variable "role_definition_name" {
  description = "azure rbac role to assign to the service principal"
  type        = string
}

// terraform state storage account id
variable "tfstate_storage_account_id" {
  description = "resource id of the storage account containing terraform state files"
  type        = string
}

// target subscription for resource deployment
variable "target_subscription_id" {
  description = "target subscription id where resources will be deployed (camunda-dev)"
  type        = string
}