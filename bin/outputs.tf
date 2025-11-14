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
