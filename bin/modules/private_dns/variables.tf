variable "private_dns_zone_name" {
  description = "The name of the private DNS zone."
  type        = string
}

variable "resource_group_name" {
  description = "The name of the resource group."
  type        = string
}

variable "vnet_name" {
  description = "The name of the virtual network."
  type        = string
}

variable "vnet_id" {
  description = "The ID of the virtual network."
  type        = string
}

variable "dns_record_name" {
  description = "The name of the DNS A record."
  type        = string
  default     = "camunda"
}

variable "container_ip_address" {
  description = "The IP address of the container instance."
  type        = string
}

variable "tags" {
  description = "A map of tags to assign to the resources."
  type        = map(string)
  default     = {}
}
