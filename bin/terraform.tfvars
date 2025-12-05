// global vars
tenant_id       = "00000000-0000-0000-0000-000000000011"
subscription_id = "00000000-0000-0000-0000-000000000012"
//management_subscription_id  = "00000000-0000-0000-0000-000000000013"
default_location = "northeurope"
tags = {
  orgunit            = "it"
  responsible        = "marlob"
  initial_costcenter = "921282504"
  category           = "infrastructure"
  environment        = "dev"
}

// resource group
camunda_resource_group_name = "rg-camunda-dev-ne-01"

// container registry
container_registry_name = "acrCamundaDev01"
container_registry_sku  = "Basic"

// user assigned identity for ACI
aci_identity_name = "aci-identity-camunda"

// container instance
container_name            = "camunda-container"
container_os_type         = "Linux"
dns_name_label            = "camunda-dev-marlob"
container_image           = "camunda-bpm-platform:latest"
container_port            = 8080
container_ip_address_type = "Public"

// private DNS zone
private_dns_zone_name = "camunda.internal"
dns_record_name       = "app"

// virtual network
vnet_name                     = "vnet-camunda-dev-ne-01"
vnet_address_space            = ["10.20.7.0/24"]
aci_subnet_name               = "subnet-aci"
aci_subnet_address_prefix     = ["10.20.7.0/26"]
default_subnet_name           = "subnet-default"
default_subnet_address_prefix = ["10.20.7.64/26"]

// static web app
web_app_name     = "webapp-camunda-dev-01"
web_app_location = "westeurope"

// service principal
service_principal_name              = "sp-subscription-creator"
service_principal_secret_expiration = "2026-12-31T23:59:59Z"
service_principal_role              = "Contributor"

// storage account for state (management subscription)
tfstate_storage_account_id = "/subscriptions/00000000-0000-0000-0000-000000000013/resourceGroups/rg-tfstate-prod-ne-01/providers/Microsoft.Storage/storageAccounts/sttfstatene01"

// postgreSQL database
postgres_server_name    = "psql-camunda-dev-ne-01"
postgres_admin_username = "camundaadmin"
postgres_admin_password = "P@ssw0rd123!"

// function app
function_app_name    = "func-camunda-dev-ne-01"
service_plan_name    = "asp-camunda-dev-ne-01"
storage_account_name = "stfunccamundane01"
app_insights_name    = "appi-camunda-dev-ne-01"
log_analytics_name   = "log-camunda-dev-ne-01"

// camunda credentials
camunda_username = "demo"
camunda_password = "demo"
// Key Vault
key_vault_name = "kv-camunda-dev-ne-01"

// Azure EA configuration (sensitive - set via environment variable TF_VAR_enrollment_account_id)
// enrollment_account_id = "00000000-0000-0000-0000-000000000015"

// Environment configuration
environment     = "dev"
simulation_mode = "true"
