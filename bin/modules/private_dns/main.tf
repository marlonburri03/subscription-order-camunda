// create private DNS zone
resource "azurerm_private_dns_zone" "camunda" {
  name                = var.private_dns_zone_name
  resource_group_name = var.resource_group_name
  tags                = var.tags
}

// link private DNS zone to VNet
resource "azurerm_private_dns_zone_virtual_network_link" "camunda" {
  name                  = "${var.vnet_name}-link"
  resource_group_name   = var.resource_group_name
  private_dns_zone_name = azurerm_private_dns_zone.camunda.name
  virtual_network_id    = var.vnet_id
  registration_enabled  = false
  tags                  = var.tags
}

// create A record for container instance
resource "azurerm_private_dns_a_record" "camunda" {
  name                = var.dns_record_name
  zone_name           = azurerm_private_dns_zone.camunda.name
  resource_group_name = var.resource_group_name
  ttl                 = 300
  records             = [var.container_ip_address]
  tags                = var.tags
}
