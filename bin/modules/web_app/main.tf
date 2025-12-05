// static web app for frontend
resource "azurerm_static_web_app" "web_app" {
  name                = var.web_app_name
  location            = var.location
  resource_group_name = var.resource_group_name
  sku_tier            = var.sku_tier
  sku_size            = var.sku_size
  tags                = var.tags

  // app settings for frontend configuration
  app_settings = {
    "API_BASE_URL"    = var.function_app_url
    "ENVIRONMENT"     = var.environment
    "SIMULATION_MODE" = var.simulation_mode
  }
}

// link static web app to function app backend
resource "azurerm_static_web_app_function_app_registration" "backend" {
  count                 = var.function_app_id != "" ? 1 : 0
  static_web_app_id     = azurerm_static_web_app.web_app.id
  function_app_id       = var.function_app_id
}
