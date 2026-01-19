// global vars
subscription_id        = "00000000-0000-0000-0000-000000000013"
tenant_id              = "00000000-0000-0000-0000-000000000011"
target_subscription_id = "00000000-0000-0000-0000-000000000012" // camunda-dev-marlon

// service principal configuration
service_principal_name = "camunda-subscription-creator"
secret_expiration_date = "2026-12-31T23:59:59Z"
role_definition_name   = "Contributor"

// terraform state storage backend (used for Storage Blob Data Contributor assignment)
tfstate_storage_account_id = "/subscriptions/00000000-0000-0000-0000-000000000013/resourceGroups/rg-tfstate-prod-ne-01/providers/Microsoft.Storage/storageAccounts/sttfstatene01"