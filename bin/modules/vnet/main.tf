// create virtual network
resource "azurerm_virtual_network" "camunda" {
  name                = var.vnet_name
  location            = var.default_location
  resource_group_name = var.resource_group_name
  address_space       = var.vnet_address_space
  tags                = var.tags
}

// create subnet for ACI with delegation
resource "azurerm_subnet" "aci" {
  name                 = var.aci_subnet_name
  resource_group_name  = var.resource_group_name
  virtual_network_name = azurerm_virtual_network.camunda.name
  address_prefixes     = var.aci_subnet_address_prefix

  // service endpoints for key vault access
  service_endpoints = ["Microsoft.KeyVault"]

  // allows the container to create network interfaces and use private IPs
  delegation {
    name = "delegation"
    service_delegation {
      name    = "Microsoft.ContainerInstance/containerGroups"
      actions = ["Microsoft.Network/virtualNetworks/subnets/action"]
    }
  }
}

// create default subnet
resource "azurerm_subnet" "default" {
  name                 = var.default_subnet_name
  resource_group_name  = var.resource_group_name
  virtual_network_name = azurerm_virtual_network.camunda.name
  address_prefixes     = var.default_subnet_address_prefix

  // service endpoints for key vault access
  service_endpoints = ["Microsoft.KeyVault"]
}
