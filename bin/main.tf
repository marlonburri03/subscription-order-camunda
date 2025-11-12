// create resource group
module "resource_group" {
  source                      = "./modules/resource_group"
  camunda_resource_group_name = var.camunda_resource_group_name
  default_location            = var.default_location
  tags                        = var.tags
}

// create container registry
module "container" {
  source                  = "./modules/container"
  container_name          = var.container_name
  container_os_type       = var.container_os_type
  dns_name_label          = var.dns_name_label
  container_registry_name = var.container_registry_name
  container_registry_sku  = var.container_registry_sku
  default_location        = var.default_location
  tags                    = var.tags
}

// role assignment 
module "role_assignment" {
  source                      = "./modules/role_assignment"
  camunda_resource_group_name = var.camunda_resource_group_name
  aci_identity_name           = var.aci_identity_name
  default_location            = var.default_location
  tags                        = var.tags
}