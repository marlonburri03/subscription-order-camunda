// global vars
subscription_id        = "00000000-0000-0000-0000-000000000013"
tenant_id              = "00000000-0000-0000-0000-000000000011"
target_subscription_id = "00000000-0000-0000-0000-000000000012" // sub-

// service principal configuration
service_principal_name = "camunda-subscription-creator"
secret_expiration_date = "2026-12-31T23:59:59Z"
role_definition_name   = "Contributor"

// terraform state storage backend
storage_account_name   = "sttfstatene01"
storage_resource_group = "rg-tfstate-prod-ne-01"
storage_container_name = "cnt-camunda-dev-ne-01"

// resource references used by bootstrap
resource_group_name        = "rg-camunda-dev-ne-01"
location                   = "northeurope"
tfstate_storage_account_id = "/subscriptions/00000000-0000-0000-0000-000000000013/resourceGroups/rg-tfstate-prod-ne-01/providers/Microsoft.Storage/storageAccounts/sttfstatene01"
acr_resource_id            = "/subscriptions/00000000-0000-0000-0000-000000000012/resourceGroups/rg-camunda-dev-ne-01/providers/Microsoft.ContainerRegistry/registries/acrCamundaDev01"