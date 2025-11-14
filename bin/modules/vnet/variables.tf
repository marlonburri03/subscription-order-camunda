variable "vnet_name" {
  description = "The name of the virtual network."
  type        = string
}

variable "default_location" {
  description = "The default location for resources."
  type        = string
}

variable "resource_group_name" {
  description = "The name of the resource group."
  type        = string
}

variable "vnet_address_space" {
  description = "The address space for the virtual network."
  type        = list(string)
  default     = ["10.20.7.0/24"]
}

variable "aci_subnet_name" {
  description = "The name of the ACI subnet."
  type        = string
  default     = "subnet-aci"
}

variable "aci_subnet_address_prefix" {
  description = "The address prefix for the ACI subnet."
  type        = list(string)
  default     = ["10.20.7.0/26"]
}

variable "default_subnet_name" {
  description = "The name of the default subnet."
  type        = string
  default     = "subnet-default"
}

variable "default_subnet_address_prefix" {
  description = "The address prefix for the default subnet."
  type        = list(string)
  default     = ["10.20.7.64/26"]
}

variable "tags" {
  description = "A map of tags to assign to the resources."
  type        = map(string)
  default     = {}
}
