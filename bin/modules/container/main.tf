// create container registry
resource "azurerm_container_registry" "camunda" {
  name                = var.container_registry_name
  resource_group_name = var.camunda_resource_group_name
  location            = var.default_location
  sku                 = var.container_registry_sku
  admin_enabled       = true
  tags                = var.tags
}

// create container group
resource "azurerm_container_group" "camunda" {
  name                = var.container_name
  location            = var.default_location
  resource_group_name = var.camunda_resource_group_name
  os_type             = var.container_os_type
  ip_address_type     = var.container_ip_address_type

  // set dns label only for public IPs
  dns_name_label = var.container_ip_address_type == "Public" ? var.dns_name_label : null

  // assign subnet ids only for private IPs
  subnet_ids = var.container_ip_address_type == "Private" ? var.subnet_ids : null

  identity {
    type         = "UserAssigned"
    identity_ids = [var.aci_identity_id]
  }

  // image pull credentials for ACR
  image_registry_credential {
    server   = azurerm_container_registry.camunda.login_server
    username = azurerm_container_registry.camunda.admin_username
    password = azurerm_container_registry.camunda.admin_password
  }

  container {
    name = var.container_name

    // create full image path
    image  = "${azurerm_container_registry.camunda.login_server}/${var.container_image}"
    cpu    = "1.0"
    memory = "1.5"

    ports {
      port     = var.container_port
      protocol = "TCP"
    }

    // postgreSQL environment variables for Camunda
    dynamic "environment_variables" {
      for_each = var.db_url != "" ? [1] : []
      content {
        name  = "DB_DRIVER"
        value = "org.postgresql.Driver"
      }
    }

    dynamic "environment_variables" {
      for_each = var.db_url != "" ? [1] : []
      content {
        name  = "DB_URL"
        value = var.db_url
      }
    }

    dynamic "environment_variables" {
      for_each = var.db_username != "" ? [1] : []
      content {
        name  = "DB_USERNAME"
        value = var.db_username
      }
    }

    dynamic "secure_environment_variables" {
      for_each = var.db_password != "" ? [1] : []
      content {
        name  = "DB_PASSWORD"
        value = var.db_password
      }
    }
  }

  exposed_port {
    port     = var.container_port
    protocol = "TCP"
  }

  tags = var.tags
}