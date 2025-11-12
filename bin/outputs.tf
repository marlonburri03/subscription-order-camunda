output "resource_group_id" {
  description = "The ID of the resource group."
  value       = module.resource_group.resource_group_id
}

output "resource_group_name" {
  description = "The name of the resource group."
  value       = module.resource_group.resource_group_name
}

output "container_registry_id" {
  description = "The ID of the container registry."
  value       = module.container.container_registry_id
}

output "container_group_id" {
  description = "The ID of the container group."
  value       = module.container.container_group_id
}