// global vars
variable "tenant_id" {
  type        = string
  description = "The tenant ID for the Azure Active Directory"
}

variable "subscription_id" {
  type        = string
  description = "The subscription ID where resources will be created"
}

variable "default_location" {
  type        = string
  description = "The Azure location where resources will be created"
}

variable "tags" {
  type        = map(string)
  description = "A map of tags to assign to the resource"
}

// resource group
variable "camunda_resource_group_name" {
  type        = string
  description = "The name of the resource group"
}


// container instance
variable "container_name" {
  type        = string
  description = "The name of the container instance"
}

variable "container_os_type" {
  type        = string
  description = "The OS type of the container instance"
}

variable "dns_name_label" {
  type        = string
  description = "The DNS name label for the container instance"
}

// container registry
variable "container_registry_name" {
  type        = string
  description = "The name of the container registry"
}

variable "container_registry_sku" {
  type        = string
  description = "The SKU of the container registry"
}

variable "container_port" {
  description = "Port exposed by the container and on the container group IP."
  type        = number
}

variable "container_image" {
  description = "The container image to deploy."
  type        = string
}

variable "container_ip_address_type" {
  description = "The type of IP address to assign to the container group (e.g., Public, Private)."
  type        = string
}

// user assigned identity for aci
variable "aci_identity_name" {
  type        = string
  description = "The name of the user-assigned managed identity for ACI"
}

variable "role_assignments" {
  description = "List of role assignments for the ACI identity."
  type = list(object({
    role_definition_name = string
    scope                = string
  }))
}

// virtual network
variable "vnet_name" {
  type        = string
  description = "The name of the virtual network"
}

variable "vnet_address_space" {
  type        = list(string)
  description = "The address space for the virtual network"
}

variable "aci_subnet_name" {
  type        = string
  description = "The name of the ACI subnet"
}

variable "aci_subnet_address_prefix" {
  type        = list(string)
  description = "The address prefix for the ACI subnet"
}

variable "default_subnet_name" {
  type        = string
  description = "The name of the default subnet"
}

variable "default_subnet_address_prefix" {
  type        = list(string)
  description = "The address prefix for the default subnet"
}

// private dns zone
variable "private_dns_zone_name" {
  type        = string
  description = "The name of the private DNS zone"
}

variable "dns_record_name" {
  type        = string
  description = "The DNS A record name for the container"
}

// postgresql database
variable "postgres_server_name" {
  type        = string
  description = "The name of the PostgreSQL Flexible Server"
}

variable "postgres_admin_username" {
  type        = string
  description = "Administrator username for PostgreSQL"
}

variable "postgres_admin_password" {
  type        = string
  description = "Administrator password for PostgreSQL"
  sensitive   = true
}

// camunda credentials
variable "camunda_username" {
  type        = string
  description = "Camunda admin username"
}

variable "camunda_password" {
  type        = string
  description = "Camunda admin password"
  sensitive   = true
}

// key vault configuration
variable "key_vault_name" {
  type        = string
  description = "The name of the Key Vault (must be globally unique, 3-24 characters)"
}

variable "key_vault_sku_name" {
  type        = string
  description = "The SKU name for the Key Vault. Possible values are standard and premium."
}

variable "key_vault_soft_delete_retention_days" {
  type        = number
  description = "The number of days that items should be retained for once soft-deleted (7-90 days)"
}

variable "key_vault_purge_protection_enabled" {
  type        = bool
  description = "Whether purge protection is enabled. Recommended for production."
}

variable "key_vault_allowed_ips" {
  type        = list(string)
  description = "List of IP addresses (CIDR format) allowed to access Key Vault. Include GitLab runner and admin IPs."
}

variable "key_vault_public_access_enabled" {
  type        = bool
  description = "Enable public network access to Key Vault. Set to true for GitLab.com runners, false for production with self-hosted runners."
}

variable "key_vault_network_acls_bypass" {
  type        = string
  description = "Specifies which traffic can bypass the network rules. Possible values are AzureServices and None."
}

variable "key_vault_network_acls_default_action" {
  type        = string
  description = "The default action when no rule matches. Possible values are Allow and Deny."
}

variable "key_vault_sp_client_id_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the Service Principal Client ID"
}

variable "key_vault_sp_client_secret_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the Service Principal Client Secret"
}

variable "key_vault_sp_tenant_id_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the Tenant ID"
}

variable "key_vault_enrollment_account_id_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the Enrollment Account ID"
}

variable "key_vault_camunda_password_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the Camunda password"
}

variable "key_vault_postgres_password_secret_name" {
  type        = string
  description = "The name of the Key Vault secret for the PostgreSQL password"
}

// azure ea configuration
variable "enrollment_account_id" {
  type        = string
  description = "The Azure Enterprise Agreement Enrollment Account ID for subscription creation"
  sensitive   = true
}

// environment configuration
variable "environment" {
  type        = string
  description = "The environment name (dev, staging, production)"
}

variable "simulation_mode" {
  type        = string
  description = "Enable simulation mode for subscription creation (true/false)"
}
