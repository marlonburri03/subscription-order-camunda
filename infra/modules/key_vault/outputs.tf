output "key_vault_id" {
  description = "The ID of the Key Vault"
  value       = azurerm_key_vault.vault.id
}

output "key_vault_uri" {
  description = "The URI of the Key Vault"
  value       = azurerm_key_vault.vault.vault_uri
}

output "key_vault_name" {
  description = "The name of the Key Vault"
  value       = azurerm_key_vault.vault.name
}

output "sp_client_id_secret_uri" {
  description = "The Key Vault secret URI for the Service Principal Client ID"
  value       = azurerm_key_vault_secret.sp_client_id.id
}

output "sp_client_secret_secret_uri" {
  description = "The Key Vault secret URI for the Service Principal Client Secret"
  value       = azurerm_key_vault_secret.sp_client_secret.id
}

output "sp_tenant_id_secret_uri" {
  description = "The Key Vault secret URI for the Tenant ID"
  value       = azurerm_key_vault_secret.sp_tenant_id.id
}

output "enrollment_account_id_secret_uri" {
  description = "The Key Vault secret URI for the Enrollment Account ID"
  value       = var.enrollment_account_id != "" ? azurerm_key_vault_secret.enrollment_account_id[0].id : ""
}

output "camunda_password_secret_uri" {
  description = "The Key Vault secret URI for the Camunda password"
  value       = var.camunda_password != "" ? azurerm_key_vault_secret.camunda_password[0].id : ""
}

output "postgres_password_secret_uri" {
  description = "The Key Vault secret URI for the PostgreSQL password"
  value       = var.postgres_password != "" ? azurerm_key_vault_secret.postgres_password[0].id : ""
}
