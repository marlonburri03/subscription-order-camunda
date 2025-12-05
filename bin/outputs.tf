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

output "vnet_id" {
  description = "Die ID des VNets für VNet Peering"
  value       = module.vnet.vnet_id
}

output "vnet_name" {
  description = "Der Name des VNets"
  value       = module.vnet.vnet_name
}

output "vnet_address_space" {
  description = "Der Address Space des VNets"
  value       = module.vnet.vnet_address_space
}

output "aci_subnet_id" {
  description = "Die Subnet-ID wo die Container Instance deployed ist"
  value       = module.vnet.aci_subnet_id
}

output "aci_subnet_address_prefix" {
  description = "Der Address Prefix des ACI Subnets"
  value       = module.vnet.aci_subnet_address_prefixes
}

output "container_ip_type" {
  description = "Der IP-Adress-Typ der Container Instance"
  value       = var.container_ip_address_type
}

// private dns outputs
output "private_dns_zone_name" {
  description = "Der Name der Private DNS Zone"
  value       = var.container_ip_address_type == "Private" ? module.private_dns[0].private_dns_zone_name : null
}

output "container_fqdn_internal" {
  description = "Der interne FQDN für das Application Gateway Backend Pool (z.B. app.camunda.internal)"
  value       = var.container_ip_address_type == "Private" ? module.private_dns[0].container_fqdn : module.container.container_fqdn
}

output "container_ip_address" {
  description = "Die IP-Adresse der Container Instance"
  value       = module.container.container_ip_address
}

// service principal outputs (from bootstrap state)
output "service_principal_client_id" {
  description = "Die Client ID (Application ID) des Service Principals"
  value       = data.terraform_remote_state.bootstrap.outputs.service_principal_client_id
}

output "service_principal_client_secret" {
  description = "Das Client Secret des Service Principals (sensibel!)"
  value       = data.terraform_remote_state.bootstrap.outputs.service_principal_client_secret
  sensitive   = true
}

output "service_principal_tenant_id" {
  description = "Die Tenant ID für den Service Principal"
  value       = data.terraform_remote_state.bootstrap.outputs.service_principal_tenant_id
}

output "service_principal_object_id" {
  description = "Die Object ID des Service Principals"
  value       = data.terraform_remote_state.bootstrap.outputs.service_principal_object_id
}

// postgreSQL outputs
output "postgres_fqdn" {
  description = "The FQDN of the PostgreSQL server"
  value       = module.postgres.postgres_fqdn
}

output "postgres_database_name" {
  description = "The name of the PostgreSQL database"
  value       = module.postgres.postgres_database_name
}

output "postgres_connection_string" {
  description = "PostgreSQL connection string"
  value       = module.postgres.connection_string
  sensitive   = true
}

// function app outputs
output "function_app_name" {
  description = "The name of the Function App"
  value       = module.function_app.function_app_name
}

output "function_app_default_hostname" {
  description = "The default hostname of the Function App"
  value       = module.function_app.function_app_default_hostname
}

output "function_app_identity_principal_id" {
  description = "The Principal ID of the Function App Managed Identity"
  value       = module.function_app.function_app_identity_principal_id
}

// static web app outputs
output "web_app_default_hostname" {
  description = "The default hostname of the Static Web App"
  value       = module.web_app.default_hostname
}
