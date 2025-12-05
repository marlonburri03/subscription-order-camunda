// sp outputs
// these are used by the main infrastructure state via remote state data source

output "service_principal_client_id" {
  description = "Client ID (Application ID) of the Service Principal"
  value       = module.service_principal.client_id
}

output "service_principal_client_secret" {
  description = "Client Secret of the Service Principal"
  value       = module.service_principal.client_secret
  sensitive   = true
}

output "service_principal_tenant_id" {
  description = "Tenant ID"
  value       = module.service_principal.tenant_id
}

output "service_principal_object_id" {
  description = "Object ID of the Service Principal"
  value       = module.service_principal.object_id
}

output "service_principal_application_id" {
  description = "Application ID"
  value       = module.service_principal.application_id
}

output "service_principal_display_name" {
  description = "Display name of the Service Principal"
  value       = module.service_principal.display_name
}
