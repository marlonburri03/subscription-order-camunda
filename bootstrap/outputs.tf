// sp outputs
// these are used by the main infrastructure state via remote state data source

output "service_principal_client_id" {
  description = "client id (application id) of the service principal"
  value       = module.service_principal.client_id
}

output "service_principal_client_secret" {
  description = "client secret of the service principal"
  value       = module.service_principal.client_secret
  sensitive   = true
}

output "service_principal_tenant_id" {
  description = "tenant id"
  value       = module.service_principal.tenant_id
}

output "service_principal_object_id" {
  description = "object id of the service principal"
  value       = module.service_principal.object_id
}

output "service_principal_application_id" {
  description = "application id"
  value       = module.service_principal.application_id
}

output "service_principal_display_name" {
  description = "display name of the service principal"
  value       = module.service_principal.display_name
}
