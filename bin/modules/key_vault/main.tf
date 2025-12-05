// Data source for current client
data "azurerm_client_config" "current" {}

// create key vault
resource "azurerm_key_vault" "vault" {
  name                          = var.key_vault_name
  location                      = var.location
  resource_group_name           = var.resource_group_name
  enabled_for_disk_encryption   = true
  tenant_id                     = data.azurerm_client_config.current.tenant_id
  soft_delete_retention_days    = var.soft_delete_retention_days
  purge_protection_enabled      = var.purge_protection_enabled
  sku_name                      = var.sku_name
  public_network_access_enabled = var.public_network_access_enabled

  // network ACLs
  network_acls {
    bypass         = var.network_acls_bypass
    default_action = var.network_acls_default_action
    ip_rules       = var.allowed_ip_ranges

    // allow access from VNet subnets
    virtual_network_subnet_ids = var.allowed_subnet_ids
  }

  tags = var.tags
}

// access policy for the current user/service principal (for Terraform management)
resource "azurerm_key_vault_access_policy" "terraform" {
  key_vault_id = azurerm_key_vault.vault.id
  tenant_id    = data.azurerm_client_config.current.tenant_id
  object_id    = data.azurerm_client_config.current.object_id

  secret_permissions = [
    "Get",
    "List",
    "Set",
    "Delete",
    "Recover",
    "Backup",
    "Restore",
    "Purge"
  ]

  certificate_permissions = [
    "Get",
    "List",
    "Create",
    "Delete"
  ]
}

// access policy for Function App (System Assigned Managed Identity)
resource "azurerm_key_vault_access_policy" "function_app" {
  count        = var.function_app_principal_id != "" ? 1 : 0
  key_vault_id = azurerm_key_vault.vault.id
  tenant_id    = data.azurerm_client_config.current.tenant_id
  object_id    = var.function_app_principal_id

  secret_permissions = [
    "Get",
    "List"
  ]
}

// access policy for ACI User Assigned Managed Identity (if needed)
resource "azurerm_key_vault_access_policy" "aci" {
  count        = var.aci_principal_id != "" ? 1 : 0
  key_vault_id = azurerm_key_vault.vault.id
  tenant_id    = data.azurerm_client_config.current.tenant_id
  object_id    = var.aci_principal_id

  secret_permissions = [
    "Get",
    "List"
  ]
}

// store sp client id
resource "azurerm_key_vault_secret" "sp_client_id" {
  name         = var.sp_client_id_secret_name
  value        = var.sp_client_id
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}

// store sp client secret
resource "azurerm_key_vault_secret" "sp_client_secret" {
  name         = var.sp_client_secret_secret_name
  value        = var.sp_client_secret
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}

// store sp tenant id
resource "azurerm_key_vault_secret" "sp_tenant_id" {
  name         = var.sp_tenant_id_secret_name
  value        = var.sp_tenant_id
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}

// store enrollment account id for EA subscription creation
resource "azurerm_key_vault_secret" "enrollment_account_id" {
  count        = var.enrollment_account_id != "" ? 1 : 0
  name         = var.enrollment_account_id_secret_name
  value        = var.enrollment_account_id
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}

// store camunda admin password
resource "azurerm_key_vault_secret" "camunda_password" {
  count        = var.camunda_password != "" ? 1 : 0
  name         = var.camunda_password_secret_name
  value        = var.camunda_password
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}

// store postgresql admin password
resource "azurerm_key_vault_secret" "postgres_password" {
  count        = var.postgres_password != "" ? 1 : 0
  name         = var.postgres_password_secret_name
  value        = var.postgres_password
  key_vault_id = azurerm_key_vault.vault.id

  depends_on = [azurerm_key_vault_access_policy.terraform]
}
