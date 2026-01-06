// bootstrap state, sp management
// this state is managed only by admin accounts locally

terraform {
  required_version = ">= 1.10.0"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
    azuread = {
      source  = "hashicorp/azuread"
      version = "~> 3.0"
    }
  }
}

provider "azurerm" {
  features {}
  subscription_id = var.subscription_id
}

provider "azuread" {
  tenant_id = var.tenant_id
}

// data source for current subscription
data "azurerm_subscription" "current" {}

// create sp using the module
module "service_principal" {
  source = "./modules/service_principal"

  service_principal_name     = var.service_principal_name
  secret_expiration_date     = var.secret_expiration_date
  role_definition_name       = var.role_definition_name
  resource_group_name        = var.resource_group_name
  location                   = var.location
  tfstate_storage_account_id = var.tfstate_storage_account_id
  target_subscription_id     = var.target_subscription_id
  acr_resource_id            = var.acr_resource_id
}
