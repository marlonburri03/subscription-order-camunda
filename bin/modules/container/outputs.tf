output "container_registry_id" {
  description = "The ID of the container registry."
  value       = azurerm_container_registry.camunda.id
}

output "container_registry_login_server" {
  description = "The login server of the container registry."
  value       = azurerm_container_registry.camunda.login_server
}

output "container_group_id" {
  description = "The ID of the container group."
  value       = azurerm_container_group.camunda.id
}

output "container_group_principal_id" {
  description = "The principal ID of the container group's managed identity."
  value       = azurerm_container_group.camunda.identity[0].principal_id
}