// global vars
tenant_id        = "00000000-0000-0000-0000-000000000011"
subscription_id  = "00000000-0000-0000-0000-000000000012"
default_location = "northeurope"

tags = {
  orgunit            = "it"
  responsible        = "marlob"
  initial_costcenter = "921282504"
  category           = "infrastructure"
  environment        = "dev"
}

// environment configuration
environment     = "dev"
simulation_mode = "true"

// resource group
camunda_resource_group_name = "rg-camunda-dev-ne-01"

// networking
// virtual network
vnet_name          = "vnet-camunda-dev-ne-01"
vnet_address_space = ["10.20.7.0/24"]

// subnets
aci_subnet_name               = "subnet-aci"
aci_subnet_address_prefix     = ["10.20.7.0/26"]
default_subnet_name           = "subnet-default"
default_subnet_address_prefix = ["10.20.7.64/26"]

// private dns zone
private_dns_zone_name = "camunda.internal"
dns_record_name       = "app"

// container infrastructure
// container registry
container_registry_name = "acrCamundaDev01"
container_registry_sku  = "Basic"

// user assigned identity for aci
aci_identity_name = "aci-identity-camunda"

// role assignments for aci identity
role_assignments = []

// container instance
container_name            = "camunda-container"
container_os_type         = "Linux"
dns_name_label            = "camunda-dev-marlob"
container_image           = "camunda-platform:latest"
container_port            = 8080
container_ip_address_type = "Public"

// database
postgres_server_name    = "psql-camunda-dev-ne-01"
postgres_admin_username = "camundaadmin"
// postgres_admin_password is provided via GitLab CI/CD variable: POSTGRES_ADMIN_PASSWORD

// camunda configuration
camunda_username = "demo"
// camunda_password is provided via GitLab CI/CD variable: CAMUNDA_PASSWORD

// key vault
key_vault_name                        = "kv-camunda-dev-ne-01"
key_vault_sku_name                    = "standard"
key_vault_soft_delete_retention_days  = 90
key_vault_purge_protection_enabled    = false
key_vault_allowed_ips                 = []
key_vault_public_access_enabled       = true
key_vault_network_acls_bypass         = "AzureServices"
key_vault_network_acls_default_action = "Allow"

// key vault secret names
key_vault_sp_client_id_secret_name          = "sp-client-id"
key_vault_sp_client_secret_secret_name      = "sp-client-secret"
key_vault_sp_tenant_id_secret_name          = "sp-tenant-id"
key_vault_enrollment_account_id_secret_name = "enrollment-account-id"
key_vault_camunda_password_secret_name      = "camunda-admin-password"
key_vault_postgres_password_secret_name     = "postgres-admin-password"

// azure enterprise agreement (optional)
// enrollment_account_id is provided via GitLab CI/CD variable if needed
enrollment_account_id = ""