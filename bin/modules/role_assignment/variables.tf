variable "camunda_resource_group_name" {
  description = "The name of the resource group where Camunda resources are deployed."
  type        = string
}

variable "aci_identity_name" {
  description = "The name of the Azure Container Instance (ACI) managed identity."
  type        = string
}

variable "default_location" {
  description = "The default location for resource deployment."
  type        = string
}

variable "role_assignments" {
  description = "List of role assignments for the ACI identity."
  type = list(object({
    role_definition_name = string
    scope                = string
  }))
  default = []
}

variable "container_registry_id" {
  description = "The ID of the container registry."
  type        = string
}

variable "container_group_principal_id" {
  description = "The principal ID of the container group's managed identity."
  type        = string
}