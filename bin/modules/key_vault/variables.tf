variable "key_vault_name" {
  description = "The name of the Key Vault. Must be globally unique (3-24 characters)."
  type        = string
  validation {
    condition     = can(regex("^[a-zA-Z0-9-]{3,24}$", var.key_vault_name))
    error_message = "Key Vault name must be 3-24 characters and contain only alphanumeric characters and hyphens."
  }
}

variable "location" {
  description = "The Azure region for the Key Vault."
  type        = string
}

variable "resource_group_name" {
  description = "The name of the resource group."
  type        = string
}

variable "sku_name" {
  description = "The SKU name for the Key Vault. Possible values are standard and premium."
  type        = string
  default     = "standard"
  validation {
    condition     = contains(["standard", "premium"], var.sku_name)
    error_message = "SKU must be either 'standard' or 'premium'."
  }
}

variable "soft_delete_retention_days" {
  description = "The number of days that items should be retained for once soft-deleted."
  type        = number
  default     = 90
  validation {
    condition     = var.soft_delete_retention_days >= 7 && var.soft_delete_retention_days <= 90
    error_message = "Soft delete retention days must be between 7 and 90."
  }
}

variable "purge_protection_enabled" {
  description = "Whether purge protection is enabled. Recommended for production."
  type        = bool
  default     = false
}

variable "public_network_access_enabled" {
  description = "Whether public network access is enabled for the Key Vault. Contoso Policy requires this to be false."
  type        = bool
  default     = false
}

variable "network_acls_bypass" {
  description = "Specifies which traffic can bypass the network rules. Possible values are AzureServices and None."
  type        = string
  default     = "AzureServices"
}

variable "network_acls_default_action" {
  description = "The default action when no rule matches. Possible values are Allow and Deny. Contoso Policy requires Deny."
  type        = string
  default     = "Deny"
}

variable "allowed_ip_ranges" {
  description = "List of IP addresses or CIDR ranges allowed to access the Key Vault."
  type        = list(string)
  default     = []
}

variable "allowed_subnet_ids" {
  description = "List of VNet subnet IDs allowed to access the Key Vault."
  type        = list(string)
  default     = []
}

variable "function_app_principal_id" {
  description = "The principal ID (object ID) of the Function App's Managed Identity."
  type        = string
  default     = ""
}

variable "aci_principal_id" {
  description = "The principal ID (object ID) of the ACI's User Assigned Managed Identity."
  type        = string
  default     = ""
}

# Service Principal secrets
variable "sp_client_id" {
  description = "The Service Principal Client ID (Application ID) to store in Key Vault."
  type        = string
  sensitive   = true
}

variable "sp_client_secret" {
  description = "The Service Principal Client Secret to store in Key Vault."
  type        = string
  sensitive   = true
}

variable "sp_tenant_id" {
  description = "The Azure AD Tenant ID to store in Key Vault."
  type        = string
}

variable "sp_client_id_secret_name" {
  description = "The name of the Key Vault secret for the Service Principal Client ID."
  type        = string
  default     = "sp-client-id"
}

variable "sp_client_secret_secret_name" {
  description = "The name of the Key Vault secret for the Service Principal Client Secret."
  type        = string
  default     = "sp-client-secret"
}

variable "sp_tenant_id_secret_name" {
  description = "The name of the Key Vault secret for the Tenant ID."
  type        = string
  default     = "sp-tenant-id"
}

# Azure EA subscription creation
variable "enrollment_account_id" {
  description = "The Azure Enterprise Agreement Enrollment Account ID."
  type        = string
  default     = ""
  sensitive   = true
}

variable "enrollment_account_id_secret_name" {
  description = "The name of the Key Vault secret for the Enrollment Account ID."
  type        = string
  default     = "enrollment-account-id"
}

# Camunda secrets
variable "camunda_password" {
  description = "The Camunda admin password to store in Key Vault."
  type        = string
  default     = ""
  sensitive   = true
}

variable "camunda_password_secret_name" {
  description = "The name of the Key Vault secret for the Camunda password."
  type        = string
  default     = "camunda-admin-password"
}

# PostgreSQL secrets
variable "postgres_password" {
  description = "The PostgreSQL admin password to store in Key Vault."
  type        = string
  default     = ""
  sensitive   = true
}

variable "postgres_password_secret_name" {
  description = "The name of the Key Vault secret for the PostgreSQL password."
  type        = string
  default     = "postgres-admin-password"
}

variable "tags" {
  description = "A map of tags to assign to the Key Vault."
  type        = map(string)
  default     = {}
}
