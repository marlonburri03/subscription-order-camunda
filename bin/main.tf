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
  source                       = "./modules/vnet"
  vnet_name                    = var.vnet_name
  default_location             = var.default_location
  resource_group_name          = var.camunda_resource_group_name
  vnet_address_space           = var.vnet_address_space
  aci_subnet_name              = var.aci_subnet_name
  aci_subnet_address_prefix    = var.aci_subnet_address_prefix
  default_subnet_name          = var.default_subnet_name
  default_subnet_address_prefix = var.default_subnet_address_prefix
  tags                         = var.tags
  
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
  aci_identity_id             = azurerm_user_assigned_identity.aci.id
  // subnet_ids                  = var.container_ip_address_type == "Private" ? [module.vnet.aci_subnet_id] : []
  subnet_ids                  = []
  tags                        = var.tags
  
  depends_on = [module.vnet]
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