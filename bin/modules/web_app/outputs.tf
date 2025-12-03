output "default_hostname" {
  description = "The default hostname of the Static Web App"
  value       = azurerm_static_web_app.web_app.default_host_name
}

output "web_app_id" {
  description = "The ID of the Static Web App"
  value       = azurerm_static_web_app.web_app.id
}

output "web_app_name" {
  description = "The name of the Static Web App"
  value       = azurerm_static_web_app.web_app.name
}
