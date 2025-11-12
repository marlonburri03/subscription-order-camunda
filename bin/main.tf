// create resource group
resource "azurerm_resource_group" "camunda" {
  name     = var.camunda_resource_group_name
  location = var.default_location

  tags = var.tags
}

// create container registry
resource "azurerm_container_registry" "camunda" {
  name                = var.container_registry_name
  resource_group_name = azurerm_resource_group.camunda.name
  location            = var.default_location
  sku                 = var.container_registry_sku
  admin_enabled       = true

  tags = var.tags
}

// create container instance
resource "azurerm_container_group" "camunda" {
  name                = var.container_name
  location            = var.default_location
  resource_group_name = azurerm_resource_group.camunda.name
  os_type             = var.container_os_type
  ip_address_type     = var.ip_address_type
  dns_name_label      = var.dns_name_label

  identity {
    type = "SystemAssigned"
  }

  container {
    name   = var.container_name
    image  = "${azurerm_container_registry.camunda.login_server}/camunda-bpm-platform:latest"
    cpu    = 0.5
    memory = 1.5

    ports {
      port     = 8080
      protocol = "TCP"
    }
  }

  image_registry_credential {
    server   = azurerm_container_registry.camunda.login_server
    username = azurerm_container_registry.camunda.admin_username
    password = azurerm_container_registry.camunda.admin_password
  }

  tags = var.tags
}

// generate random UUID for role assignment
resource "random_uuid" "acr_pull_guid" {}

// assign AcrPull role to ACI
resource "azurerm_role_assignment" "acr_pull" {
  name                 = random_uuid.acr_pull_guid.result
  scope                = azurerm_container_registry.camunda.id
  role_definition_name = "AcrPull"
  principal_id         = azurerm_container_group.camunda.identity[0].principal_id

  depends_on = [azurerm_container_group.camunda, azurerm_container_registry.camunda]
}

// Add delay to allow RBAC propagation
resource "time_sleep" "rbac_propagation" {
  create_duration = "45s"

  depends_on = [azurerm_role_assignment.acr_pull]
}