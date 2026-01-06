// create managed identity for aci
resource "azurerm_user_assigned_identity" "aci" {
  resource_group_name = module.resource_group.resource_group_name
  location            = var.default_location
  name                = var.aci_identity_name
  tags                = var.tags
}

// create resource group
module "resource_group" {
  source                      = "./modules/resource_group"
  camunda_resource_group_name = var.camunda_resource_group_name
  default_location            = var.default_location
  tags                        = var.tags
}

// create virtual network
module "vnet" {
  source                        = "./modules/vnet"
  vnet_name                     = var.vnet_name
  default_location              = var.default_location
  resource_group_name           = var.camunda_resource_group_name
  vnet_address_space            = var.vnet_address_space
  aci_subnet_name               = var.aci_subnet_name
  aci_subnet_address_prefix     = var.aci_subnet_address_prefix
  default_subnet_name           = var.default_subnet_name
  default_subnet_address_prefix = var.default_subnet_address_prefix
  tags                          = var.tags

  depends_on = [module.resource_group]
}

// create postgresql database for camunda
module "postgres" {
  source                  = "./modules/postgres"
  postgres_server_name    = var.postgres_server_name
  resource_group_name     = module.resource_group.resource_group_name
  location                = var.default_location
  postgres_admin_username = var.postgres_admin_username
  postgres_admin_password = var.postgres_admin_password
  tags                    = var.tags

  depends_on = [module.vnet]
}

// create container registry
module "container" {
  source                      = "./modules/container"
  container_name              = var.container_name
  container_os_type           = var.container_os_type
  dns_name_label              = var.dns_name_label
  container_registry_name     = var.container_registry_name
  container_registry_sku      = var.container_registry_sku
  default_location            = var.default_location
  camunda_resource_group_name = var.camunda_resource_group_name
  container_ip_address_type   = var.container_ip_address_type
  container_port              = var.container_port
  container_image             = var.container_image
  // pass user-assigned identity ID for ACI authentication
  aci_identity_id = azurerm_user_assigned_identity.aci.id
  // postgresql connection details for camunda database
  db_url      = module.postgres.connection_string
  db_username = var.postgres_admin_username
  db_password = var.postgres_admin_password
  // enable vnet integration for private ip
  subnet_ids = var.container_ip_address_type == "Private" ? [module.vnet.aci_subnet_id] : []
  tags       = var.tags

  depends_on = [module.vnet, module.postgres]
}

// create private dns zone and a record for container (only for private ip)
module "private_dns" {
  count = var.container_ip_address_type == "Private" ? 1 : 0

  source                = "./modules/private_dns"
  private_dns_zone_name = var.private_dns_zone_name
  resource_group_name   = var.camunda_resource_group_name
  vnet_name             = var.vnet_name
  vnet_id               = module.vnet.vnet_id
  dns_record_name       = var.dns_record_name
  container_ip_address  = module.container.container_ip_address
  tags                  = var.tags

  depends_on = [module.container, module.vnet]
}

// create role assignments
module "role_assignment" {
  source                       = "./modules/role_assignment"
  camunda_resource_group_name  = var.camunda_resource_group_name
  aci_identity_name            = var.aci_identity_name
  default_location             = var.default_location
  role_assignments             = var.role_assignments
  container_registry_id        = module.container.container_registry_id
  container_group_principal_id = azurerm_user_assigned_identity.aci.principal_id
}

// grant sp acrpush rights for gitlab ci/cd
resource "azurerm_role_assignment" "sp_acr_push" {
  scope                = module.container.container_registry_id
  role_definition_name = "AcrPush"
  principal_id         = data.terraform_remote_state.bootstrap.outputs.service_principal_object_id
}

// reference service principal from bootstrap state
// the service principal is managed separately by admin accounts in bootstrap/
data "terraform_remote_state" "bootstrap" {
  backend = "azurerm"
  config = {
    subscription_id      = "00000000-0000-0000-0000-000000000013"
    use_azuread_auth     = true
    resource_group_name  = "rg-tfstate-prod-ne-01"
    storage_account_name = "sttfstatene01"
    container_name       = "cnt-camunda-dev-ne-01"
    key                  = "camunda-bootstrap.tfstate"
  }
}

// create key vault for secrets management
module "key_vault" {
  source              = "./modules/key_vault"
  key_vault_name      = var.key_vault_name
  location            = var.default_location
  resource_group_name = module.resource_group.resource_group_name

  // key vault configuration
  sku_name                   = var.key_vault_sku_name
  soft_delete_retention_days = var.key_vault_soft_delete_retention_days
  purge_protection_enabled   = var.key_vault_purge_protection_enabled

  // network configuration: public access for gitlab.com runners (dev) or deny for self-hosted runners (prod)
  public_network_access_enabled = var.key_vault_public_access_enabled
  network_acls_default_action   = var.key_vault_network_acls_default_action
  network_acls_bypass           = var.key_vault_network_acls_bypass

  // allow access from gitlab runner and any admin ips
  allowed_ip_ranges = var.key_vault_allowed_ips

  // allow access from vnet subnets
  allowed_subnet_ids = [
    module.vnet.default_subnet_id,
    module.vnet.aci_subnet_id
  ]

  // pass sp credentials from the bootstrap state
  sp_client_id     = data.terraform_remote_state.bootstrap.outputs.service_principal_client_id
  sp_client_secret = data.terraform_remote_state.bootstrap.outputs.service_principal_client_secret
  sp_tenant_id     = data.terraform_remote_state.bootstrap.outputs.service_principal_tenant_id

  // key vault secret names for service principal
  sp_client_id_secret_name     = var.key_vault_sp_client_id_secret_name
  sp_client_secret_secret_name = var.key_vault_sp_client_secret_secret_name
  sp_tenant_id_secret_name     = var.key_vault_sp_tenant_id_secret_name

  // pass aci principal id for access policy
  aci_principal_id = azurerm_user_assigned_identity.aci.principal_id

  // store enrollment account id
  enrollment_account_id             = var.enrollment_account_id
  enrollment_account_id_secret_name = var.key_vault_enrollment_account_id_secret_name

  // store camunda and postgresql passwords
  camunda_password              = var.camunda_password
  camunda_password_secret_name  = var.key_vault_camunda_password_secret_name
  postgres_password             = var.postgres_admin_password
  postgres_password_secret_name = var.key_vault_postgres_password_secret_name

  tags = var.tags

  depends_on = [module.vnet]
}