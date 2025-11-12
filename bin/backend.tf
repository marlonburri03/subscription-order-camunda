terraform {
  backend "azurerm" {
    subscription_id                 = "00000000-0000-0000-0000-000000000013"
    use_azuread_auth                = true
    resource_group_name             = "rg-tfstate-prod-ne-01"
    storage_account_name            = "sttfstatene01"
    container_name                  = "cnt-camunda-dev-ne-01"
    key                             = "camunda-marlob.tfstate"
  }
}