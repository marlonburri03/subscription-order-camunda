// create static web app
resource "azurerm_static_web_app" "web_app" {
  name                = var.web_app_name
  location            = var.location
  resource_group_name = var.resource_group_name
  tags                = var.tags
}