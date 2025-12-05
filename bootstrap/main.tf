// bootstrap state, sp management
// this state is managed ONLY by Admin accounts locally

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
  storage_account_name       = var.storage_account_name
  storage_resource_group     = var.storage_resource_group
  storage_container_name     = var.storage_container_name
}
