// create managed identity for ACI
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

// create PostgreSQL database for Camunda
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
  // Pass user-assigned identity ID for ACI authentication
  aci_identity_id = azurerm_user_assigned_identity.aci.id
  // Enable VNet integration for Private IP
  subnet_ids = var.container_ip_address_type == "Private" ? [module.vnet.aci_subnet_id] : []
  // PostgreSQL connection details
  db_url      = "jdbc:postgresql://${module.postgres.postgres_fqdn}:5432/${module.postgres.postgres_database_name}?sslmode=require"
  db_username = var.postgres_admin_username
  db_password = var.postgres_admin_password
  tags        = var.tags

  depends_on = [module.vnet, module.postgres]
}

// create private DNS zone and A record for container (only for Private IP)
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

//create static web app
module "web_app" {
  source              = "./modules/web_app"
  web_app_name        = var.web_app_name
  location            = var.web_app_location
  resource_group_name = var.camunda_resource_group_name

  // backend integration, will be populated after function_app is created
  function_app_url = "" // populated in outputs or manually after first apply
  function_app_id  = "" // populated in outputs or manually after first apply

  // configuration for frontend
  environment     = var.environment
  simulation_mode = var.simulation_mode

  tags = var.tags

  depends_on = [module.resource_group]
}

// create function app for camunda integration
module "function_app" {
  source               = "./modules/function_app"
  function_app_name    = var.function_app_name
  resource_group_name  = module.resource_group.resource_group_name
  location             = var.default_location
  service_plan_name    = var.service_plan_name
  storage_account_name = var.storage_account_name
  app_insights_name    = var.app_insights_name
  log_analytics_name   = var.log_analytics_name

  // cors configuration - allow static web app
  cors_allowed_origins = [
    "https://${module.web_app.default_hostname}",
    "http://localhost:3000" // for local development
  ]

  // simulation mode
  simulation_mode = var.simulation_mode

  // key vault secret URIs (will be populated after key_vault module is created)
  key_vault_sp_client_id_uri          = "" // populated in second apply after key_vault exists
  key_vault_sp_client_secret_uri      = ""
  key_vault_sp_tenant_id_uri          = ""
  key_vault_enrollment_account_id_uri = ""

  app_settings = {
    "CAMUNDA_URL"      = var.container_ip_address_type == "Private" ? "http://${var.dns_record_name}.${var.private_dns_zone_name}:8080/engine-rest" : "http://${module.container.container_ip_address}:8080/engine-rest"
    "CAMUNDA_USERNAME" = var.camunda_username
    "CAMUNDA_PASSWORD" = var.camunda_password
  }
  tags = var.tags

  depends_on = [module.container, module.web_app]
}

// Reference Service Principal from Bootstrap State
// The Service Principal is managed separately by Admin accounts in bin-bootstrap/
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

  // Network configuration: public access for GitLab.com runners (dev) or deny for self-hosted runners (prod)
  public_network_access_enabled = var.key_vault_public_access_enabled
  network_acls_default_action   = var.key_vault_public_access_enabled ? "Allow" : "Deny"
  network_acls_bypass           = "AzureServices"

  // allow access from GitLab runner and any admin IPs
  allowed_ip_ranges = var.key_vault_allowed_ips

  // allow access from VNet subnets
  allowed_subnet_ids = [
    module.vnet.default_subnet_id,
    module.vnet.aci_subnet_id
  ]

  // pass sp credentials from the bootstrap state
  sp_client_id     = data.terraform_remote_state.bootstrap.outputs.service_principal_client_id
  sp_client_secret = data.terraform_remote_state.bootstrap.outputs.service_principal_client_secret
  sp_tenant_id     = data.terraform_remote_state.bootstrap.outputs.service_principal_tenant_id

  // pass function app principal ID for access policy
  function_app_principal_id = module.function_app.function_app_identity_principal_id

  // pass ACI principal ID for access policy (optional)
  aci_principal_id = azurerm_user_assigned_identity.aci.principal_id

  // store enrollment account ID
  enrollment_account_id = var.enrollment_account_id

  // store camunda and postgreSQL passwords
  camunda_password  = var.camunda_password
  postgres_password = var.postgres_admin_password

  tags = var.tags

  depends_on = [module.function_app]
}