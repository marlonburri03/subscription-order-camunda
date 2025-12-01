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
  tags       = var.tags

  depends_on = [module.vnet]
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
  tags                = var.tags

  depends_on = [module.resource_group]
}

// create service principal for Camunda
module "service_principal" {
  source                      = "./modules/service_principal"
  service_principal_name      = var.service_principal_name
  secret_expiration_date      = var.service_principal_secret_expiration
  role_definition_name        = var.service_principal_role
  resource_group_name         = var.camunda_resource_group_name
  location                    = var.default_location
  tfstate_storage_account_id  = var.tfstate_storage_account_id

  depends_on = [module.resource_group]
}