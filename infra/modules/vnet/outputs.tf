output "vnet_id" {
  description = "The ID of the virtual network."
  value       = azurerm_virtual_network.camunda.id
}

output "vnet_name" {
  description = "The name of the virtual network."
  value       = azurerm_virtual_network.camunda.name
}

output "vnet_address_space" {
  description = "The address space of the virtual network."
  value       = azurerm_virtual_network.camunda.address_space
}

output "aci_subnet_id" {
  description = "The ID of the ACI subnet."
  value       = azurerm_subnet.aci.id
}

output "aci_subnet_address_prefixes" {
  description = "The address prefixes of the ACI subnet."
  value       = azurerm_subnet.aci.address_prefixes
}

output "default_subnet_id" {
  description = "The ID of the default subnet."
  value       = azurerm_subnet.default.id
}

output "default_subnet_address_prefixes" {
  description = "The address prefixes of the default subnet."
  value       = azurerm_subnet.default.address_prefixes
}
