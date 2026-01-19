variable "service_principal_name" {
  description = "name of the service principal"
  type        = string
}

variable "secret_expiration_date" {
  description = "expiration date for the client secret (RFC3339 format)"
  type        = string
}

variable "role_definition_name" {
  description = "azure role to assign to the service principal"
  type        = string
}

variable "tfstate_storage_account_id" {
  description = "resource id of the storage account containing terraform state files (optional)"
  type        = string
}
variable "target_subscription_id" {
  description = "target subscription id where resources will be deployed (camunda-dev)"
  type        = string
}
