// create resource group
resource "azurerm_resource_group" "camunda" {
  name     = var.camunda_resource_group_name
  location = var.default_location

  tags = var.tags
}