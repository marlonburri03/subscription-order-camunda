output "client_id" {
  description = "The Application (client) ID of the Service Principal"
  value       = azuread_application.camunda_sp.client_id
}

output "client_secret" {
  description = "The client secret for the Service Principal"
  value       = azuread_application_password.camunda_sp_secret.value
  sensitive   = true
}

output "tenant_id" {
  description = "The Azure AD Tenant ID"
  value       = data.azuread_client_config.current.tenant_id
}

output "object_id" {
  description = "The Object ID of the Service Principal"
  value       = azuread_service_principal.camunda_sp.object_id
}

output "application_id" {
  description = "The Application ID (same as client_id)"
  value       = azuread_application.camunda_sp.client_id
}

output "display_name" {
  description = "The display name of the Service Principal"
  value       = azuread_application.camunda_sp.display_name
}