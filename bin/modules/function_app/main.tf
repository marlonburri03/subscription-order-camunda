// storage account for function app
resource "azurerm_storage_account" "functions" {
  name                       = var.storage_account_name
  resource_group_name        = var.resource_group_name
  location                   = var.location
  account_tier               = "Standard"
  account_replication_type   = "LRS"
  min_tls_version            = "TLS1_2"
  https_traffic_only_enabled = true
  tags                       = var.tags
}

// log analytics workspace
resource "azurerm_log_analytics_workspace" "main" {
  name                = var.log_analytics_name
  resource_group_name = var.resource_group_name
  location            = var.location
  sku                 = "PerGB2018"
  retention_in_days   = 30
  tags                = var.tags
}

// application insights
resource "azurerm_application_insights" "main" {
  name                = var.app_insights_name
  resource_group_name = var.resource_group_name
  location            = var.location
  application_type    = "web"
  workspace_id        = azurerm_log_analytics_workspace.main.id
  tags                = var.tags
}

// app service plan
resource "azurerm_service_plan" "functions" {
  name                = var.service_plan_name
  resource_group_name = var.resource_group_name
  location            = var.location
  os_type             = "Linux"
  sku_name            = "Y1"
  tags                = var.tags
}

// function app
resource "azurerm_linux_function_app" "main" {
  name                       = var.function_app_name
  resource_group_name        = var.resource_group_name
  location                   = var.location
  service_plan_id            = azurerm_service_plan.functions.id
  storage_account_name       = azurerm_storage_account.functions.name
  storage_account_access_key = azurerm_storage_account.functions.primary_access_key
  https_only                 = true

  site_config {
    application_stack {
      python_version = "3.11"
    }
    application_insights_connection_string = azurerm_application_insights.main.connection_string
    minimum_tls_version                    = "1.2"
    ftps_state                             = "FtpsOnly"

    // cors configuration for static web app
    cors {
      allowed_origins     = var.cors_allowed_origins
      support_credentials = false
    }
  }

  identity {
    type = "SystemAssigned"
  }

  app_settings = merge(var.app_settings, {
    "FUNCTIONS_WORKER_RUNTIME"                 = "python"
    "FUNCTIONS_EXTENSION_VERSION"              = "~4"
    "AzureWebJobsStorage"                      = "DefaultEndpointsProtocol=https;AccountName=${azurerm_storage_account.functions.name};AccountKey=${azurerm_storage_account.functions.primary_access_key};EndpointSuffix=core.windows.net"
    "WEBSITE_CONTENTAZUREFILECONNECTIONSTRING" = "DefaultEndpointsProtocol=https;AccountName=${azurerm_storage_account.functions.name};AccountKey=${azurerm_storage_account.functions.primary_access_key};EndpointSuffix=core.windows.net"
    "WEBSITE_CONTENTSHARE"                     = "${var.function_app_name}-content"
    "APPLICATIONINSIGHTS_CONNECTION_STRING"    = azurerm_application_insights.main.connection_string
    "SCM_DO_BUILD_DURING_DEPLOYMENT"           = "true"
    "ENABLE_ORYX_BUILD"                        = "true"
    "PYTHON_ENABLE_WORKER_EXTENSIONS"          = "1"
    "WEBSITE_RUN_FROM_PACKAGE"                 = "0"

    // key vault references for sp credentials
    "AZURE_CLIENT_ID"     = var.key_vault_sp_client_id_uri != "" ? "@Microsoft.KeyVault(SecretUri=${var.key_vault_sp_client_id_uri})" : ""
    "AZURE_CLIENT_SECRET" = var.key_vault_sp_client_secret_uri != "" ? "@Microsoft.KeyVault(SecretUri=${var.key_vault_sp_client_secret_uri})" : ""
    "AZURE_TENANT_ID"     = var.key_vault_sp_tenant_id_uri != "" ? "@Microsoft.KeyVault(SecretUri=${var.key_vault_sp_tenant_id_uri})" : ""

    // enrollment account id from key vault (if provided)
    "ENROLLMENT_ACCOUNT_ID" = var.key_vault_enrollment_account_id_uri != "" ? "@Microsoft.KeyVault(SecretUri=${var.key_vault_enrollment_account_id_uri})" : ""

    // simulation mode flag
    "SIMULATION_MODE" = var.simulation_mode
  })

  tags = var.tags
}