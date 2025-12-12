output "postgres_fqdn" {
  description = "PostgreSQL Server FQDN"
  value       = azurerm_postgresql_flexible_server.camunda.fqdn
}

output "postgres_database_name" {
  description = "PostgreSQL Database Name"
  value       = azurerm_postgresql_flexible_server_database.camunda.name
}

output "postgres_server_id" {
  description = "PostgreSQL Server ID"
  value       = azurerm_postgresql_flexible_server.camunda.id
}

output "connection_string" {
  description = "PostgreSQL Connection String"
  # Enforce SSL for Azure PostgreSQL Flexible Server
  value       = "jdbc:postgresql://${azurerm_postgresql_flexible_server.camunda.fqdn}:5432/${azurerm_postgresql_flexible_server_database.camunda.name}?sslmode=require"
  sensitive   = true
}