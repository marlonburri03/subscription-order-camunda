// data source for current subscription
data "azurerm_subscription" "current" {}

// data source for current Azure AD config
data "azuread_client_config" "current" {}

// create the app registration
resource "azuread_application" "camunda_sp" {
  display_name = var.service_principal_name
  owners       = [data.azuread_client_config.current.object_id]

  lifecycle {
    ignore_changes = [owners]
  }
}

// create service principal
resource "azuread_service_principal" "camunda_sp" {
  client_id = azuread_application.camunda_sp.client_id
  owners    = [data.azuread_client_config.current.object_id]

  lifecycle {
    ignore_changes = [owners]
  }
}

// create client secret
resource "azuread_application_password" "camunda_sp_secret" {
  application_id = azuread_application.camunda_sp.id
  display_name   = "Camunda Subscription Creator Secret"
  end_date       = var.secret_expiration_date
}

// assign contributor to the Service Principal
resource "azurerm_role_assignment" "camunda_contributor" {
  scope                            = data.azurerm_subscription.current.id
  role_definition_name             = var.role_definition_name
  principal_id                     = azuread_service_principal.camunda_sp.object_id
  skip_service_principal_aad_check = true

  lifecycle {
    create_before_destroy = true
  }
}

// assign storage contributor for tofu state access
resource "azurerm_role_assignment" "storage_blob_contributor" {
  count                            = var.tfstate_storage_account_id != "" ? 1 : 0
  scope                            = var.tfstate_storage_account_id
  role_definition_name             = "Storage Blob Data Contributor"
  principal_id                     = azuread_service_principal.camunda_sp.object_id
  skip_service_principal_aad_check = true

  lifecycle {
    create_before_destroy = true
  }
}

// assign contributor to the Service Principal on Target Subscription (Camunda-Dev)
resource "azurerm_role_assignment" "camunda_contributor_target" {
  count                            = var.target_subscription_id != "" ? 1 : 0
  scope                            = "/subscriptions/${var.target_subscription_id}"
  role_definition_name             = var.role_definition_name
  principal_id                     = azuread_service_principal.camunda_sp.object_id
  skip_service_principal_aad_check = true

  lifecycle {
    create_before_destroy = true
  }
}

// assign User Access Administrator role for Service Principal on Target Subscription
resource "azurerm_role_assignment" "user_access_admin_target" {
  count                            = var.target_subscription_id != "" ? 1 : 0
  scope                            = "/subscriptions/${var.target_subscription_id}"
  role_definition_name             = "User Access Administrator"
  principal_id                     = azuread_service_principal.camunda_sp.object_id
  skip_service_principal_aad_check = true

  lifecycle {
    create_before_destroy = true
  }
}

