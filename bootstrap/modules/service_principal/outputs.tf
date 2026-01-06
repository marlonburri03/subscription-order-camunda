output "client_id" {
  description = "the application (client) id of the service principal"
  value       = azuread_application.camunda_sp.client_id
}

output "client_secret" {
  description = "the client secret for the service principal"
  value       = azuread_application_password.camunda_sp_secret.value
  sensitive   = true
}

output "tenant_id" {
  description = "the azure ad tenant id"
  value       = data.azuread_client_config.current.tenant_id
}

output "object_id" {
  description = "the object id of the service principal"
  value       = azuread_service_principal.camunda_sp.object_id
}

output "application_id" {
  description = "the application id (same as client_id)"
  value       = azuread_application.camunda_sp.client_id
}

output "display_name" {
  description = "the display name of the service principal"
  value       = azuread_application.camunda_sp.display_name
}