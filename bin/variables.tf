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
  default     = "Public"
}

// user assigned identity for ACI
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
  default = []
}

// virtual network
variable "vnet_name" {
  type        = string
  description = "The name of the virtual network"
}

variable "vnet_address_space" {
  type        = list(string)
  description = "The address space for the virtual network"
  default     = ["10.20.7.0/24"]
}

variable "aci_subnet_name" {
  type        = string
  description = "The name of the ACI subnet"
  default     = "subnet-aci"
}

variable "aci_subnet_address_prefix" {
  type        = list(string)
  description = "The address prefix for the ACI subnet"
  default     = ["10.20.7.0/26"]
}

variable "default_subnet_name" {
  type        = string
  description = "The name of the default subnet"
  default     = "subnet-default"
}

variable "default_subnet_address_prefix" {
  type        = list(string)
  description = "The address prefix for the default subnet"
  default     = ["10.20.7.64/26"]
}

// private DNS zone
variable "private_dns_zone_name" {
  type        = string
  description = "The name of the private DNS zone"
  default     = "camunda.internal"
}

variable "dns_record_name" {
  type        = string
  description = "The DNS A record name for the container"
  default     = "app"
}

// static web app
variable "web_app_name" {
  description = "The name of the static web app."
  type        = string
}

variable "web_app_location" {
  description = "The location of the static web app."
  type        = string
}

// service principal
variable "service_principal_name" {
  type        = string
  description = "The name of the Service Principal"
  default     = "camunda-subscription-creator"
}

variable "service_principal_secret_expiration" {
  type        = string
  description = "Expiration date for the Service Principal client secret (RFC3339 format)"
  default     = "2026-12-31T23:59:59Z"
}

variable "service_principal_role" {
  type        = string
  description = "Azure role to assign to the Service Principal"
  default     = "Contributor"
}

variable "tfstate_storage_account_id" {
  type        = string
  description = "Resource ID of the Storage Account containing Terraform state files (optional)"
}

// postgreSQL database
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

// function app
variable "function_app_name" {
  type        = string
  description = "The name of the Function App"
}

variable "service_plan_name" {
  type        = string
  description = "The name of the App Service Plan"
}

variable "storage_account_name" {
  type        = string
  description = "The name of the Storage Account for Function App"
}

variable "app_insights_name" {
  type        = string
  description = "The name of Application Insights"
}

variable "log_analytics_name" {
  type        = string
  description = "The name of Log Analytics Workspace"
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

// azure EA configuration
variable "enrollment_account_id" {
  type        = string
  description = "The Azure Enterprise Agreement Enrollment Account ID for subscription creation"
  default     = ""
  sensitive   = true
}

// environment configuration
variable "environment" {
  type        = string
  description = "The environment name (dev, staging, production)"
  default     = "dev"
}

variable "simulation_mode" {
  type        = string
  description = "Enable simulation mode for subscription creation (true/false)"
  default     = "true"
}
