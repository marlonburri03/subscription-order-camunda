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

variable "container_sku" {
  type        = string
  description = "The SKU of the container instance"
}

variable "container_availability_zone" {
  type        = string
  description = "The availability zone for the container instance"
}

variable "container_image_type" {
  type        = string
  description = "The image type for the container instance"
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

variable "ip_address_type" {
  type        = string
  description = "The IP address type for the container instance"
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
