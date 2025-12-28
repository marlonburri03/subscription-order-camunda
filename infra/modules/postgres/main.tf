// PostgreSQL Flexible Server
resource "azurerm_postgresql_flexible_server" "camunda" {
  name                   = var.postgres_server_name
  resource_group_name    = var.resource_group_name
  location               = var.location
  version                = "15"
  administrator_login    = var.postgres_admin_username
  administrator_password = var.postgres_admin_password
  zone                   = "1"
  storage_mb             = 32768
  sku_name               = "B_Standard_B1ms"

  tags = var.tags
}

// PostgreSQL Database
resource "azurerm_postgresql_flexible_server_database" "camunda" {
  name      = "camunda"
  server_id = azurerm_postgresql_flexible_server.camunda.id
  collation = "en_US.utf8"
  charset   = "UTF8"
}

// Firewall Rule für Azure Services
resource "azurerm_postgresql_flexible_server_firewall_rule" "azure_services" {
  name             = "allow-azure-services"
  server_id        = azurerm_postgresql_flexible_server.camunda.id
  start_ip_address = "0.0.0.0"
  end_ip_address   = "0.0.0.0"
}