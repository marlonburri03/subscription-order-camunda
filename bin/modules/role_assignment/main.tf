// assign acrpull role to container group
resource "azurerm_role_assignment" "acr_pull" {
  scope                = var.container_registry_id
  role_definition_name = "AcrPull"
  principal_id         = var.container_group_principal_id
}

// assign custom role assignments from input variable
resource "azurerm_role_assignment" "custom" {
  for_each = { for idx, ra in var.role_assignments : idx => ra }

  scope                = each.value.scope
  role_definition_name = each.value.role_definition_name
  principal_id         = var.container_group_principal_id
}