variable "service_principal_name" {
  description = "Name of the Service Principal"
  type        = string
}

variable "secret_expiration_date" {
  description = "Expiration date for the client secret (RFC3339 format)"
  type        = string
}

variable "role_definition_name" {
  description = "Azure role to assign to the Service Principal"
  type        = string
}

variable "resource_group_name" {
  description = "Name of the resource group (for reference)"
  type        = string
}

variable "location" {
  description = "Azure region"
  type        = string
}

variable "tfstate_storage_account_id" {
  description = "Resource ID of the Storage Account containing Terraform state files (optional)"
  type        = string
  default     = ""
}
variable "target_subscription_id" {
  description = "Target subscription ID where resources will be deployed (Camunda-Dev)"
  type        = string
  default     = ""
}

variable "acr_resource_id" {
  description = "Resource ID of the Azure Container Registry for AcrPush role assignment"
  type        = string
  default     = ""
}
