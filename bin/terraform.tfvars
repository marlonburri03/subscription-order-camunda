// global vars
tenant_id                   = "00000000-0000-0000-0000-000000000011"
subscription_id             = "00000000-0000-0000-0000-000000000012"
//management_subscription_id  = "00000000-0000-0000-0000-000000000013"
default_location            = "northeurope"
tags = {
  orgunit                   = "it"
  owner                     = "marlob"
  kostenstelle              = "-"
}

// resource group
camunda_resource_group_name = "rg-camunda-dev-ne-01"

// container registry
container_registry_name = "acrCamundaDev01"
container_registry_sku  = "Basic"

// user assigned identity for ACI
aci_identity_name = "aci-identity-camunda"

// container instance
container_name              = "camunda-container"
container_os_type           = "Linux"
ip_address_type             = "Public"
dns_name_label              = "camunda-dev-marlob"
container_availability_zone = "2"
container_sku               = "Standard"
container_image_type        = "Public"
container_image             = "camunda-bpm-platform:latest"
container_port              = 8080




