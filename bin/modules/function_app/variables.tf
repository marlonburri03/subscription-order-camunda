variable "function_app_name" {
  description = "Name of the Function App"
  type        = string
}

variable "resource_group_name" {
  description = "Name of the resource group"
  type        = string
}

variable "location" {
  description = "Azure region for resources"
  type        = string
}

variable "service_plan_name" {
  description = "Name of the App Service Plan"
  type        = string
}

variable "storage_account_name" {
  description = "Name of the Storage Account for Function App"
  type        = string
}

variable "app_insights_name" {
  description = "Name of Application Insights"
  type        = string
}

variable "log_analytics_name" {
  description = "Name of Log Analytics Workspace"
  type        = string
}

variable "app_settings" {
  description = "Additional app settings for the Function App"
  type        = map(string)
  default     = {}
}

variable "cors_allowed_origins" {
  description = "List of allowed origins for CORS (e.g., Static Web App URL)"
  type        = list(string)
  default     = ["http://localhost:3000"]
}

variable "key_vault_sp_client_id_uri" {
  description = "Key Vault secret URI for Service Principal Client ID"
  type        = string
  default     = ""
}

variable "key_vault_sp_client_secret_uri" {
  description = "Key Vault secret URI for Service Principal Client Secret"
  type        = string
  default     = ""
}

variable "key_vault_sp_tenant_id_uri" {
  description = "Key Vault secret URI for Service Principal Tenant ID"
  type        = string
  default     = ""
}

variable "key_vault_enrollment_account_id_uri" {
  description = "Key Vault secret URI for EA Enrollment Account ID"
  type        = string
  default     = ""
}

variable "simulation_mode" {
  description = "Enable simulation mode for subscription creation (true/false)"
  type        = string
  default     = "true"
}

variable "tags" {
  description = "Tags to apply to all resources"
  type        = map(string)
  default     = {}
}