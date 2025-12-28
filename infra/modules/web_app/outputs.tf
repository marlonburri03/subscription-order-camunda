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

output "api_key" {
  description = "The API key (deployment token) for the Static Web App"
  value       = azurerm_static_web_app.web_app.api_key
  sensitive   = true
}

output "url" {
  description = "The full URL of the Static Web App"
  value       = "https://${azurerm_static_web_app.web_app.default_host_name}"
}
