variable "container_name" {
  description = "The name of the container."
  type        = string
}

variable "container_os_type" {
  description = "The operating system type of the container (e.g., Linux, Windows)."
  type        = string
}

variable "dns_name_label" {
  description = "The DNS name label for the container instance."
  type        = string
}

variable "container_registry_name" {
  description = "The name of the container registry."
  type        = string
}

variable "container_registry_sku" {
  description = "The SKU of the container registry."
  type        = string
}

variable "default_location" {
  description = "The default location for resources."
  type        = string
}

variable "tags" {
  description = "A map of tags to assign to the resources."
  type        = map(string)
}

variable "camunda_resource_group_name" {
  description = "The name of the resource group."
  type        = string
}

variable "aci_identity_id" {
  description = "The ID of the user-assigned managed identity for ACI."
  type        = string
}

variable "container_image" {
  description = "The container image to deploy."
  type        = string
}

variable "container_port" {
  description = "Port exposed by the container and on the container group IP."
  type        = number
}

variable "container_ip_address_type" {
  description = "The type of IP address to assign to the container group (e.g., Public, Private)."
  type        = string
}

variable "subnet_ids" {
  description = "List of subnet IDs for private container instances."
  type        = list(string)
}

variable "db_url" {
  description = "PostgreSQL JDBC connection URL"
  type        = string
  default     = ""
}

variable "db_username" {
  description = "PostgreSQL database username"
  type        = string
  default     = ""
}

variable "db_password" {
  description = "PostgreSQL database password"
  type        = string
  sensitive   = true
  default     = ""
}
