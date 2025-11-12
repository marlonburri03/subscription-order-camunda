// generate random UUID for role assignment
resource "random_uuid" "acr_pull_guid" {}

// assign AcrPull role to ACI
resource "azurerm_role_assignment" "acr_pull" {
  name                 = random_uuid.acr_pull_guid.result
  scope                = azurerm_container_registry.camunda.id
  role_definition_name = "AcrPull"
  principal_id         = azurerm_container_group.camunda.identity[0].principal_id

  depends_on = [azurerm_container_group.camunda, azurerm_container_registry.camunda]
}

// Add delay to allow RBAC propagation
resource "time_sleep" "rbac_propagation" {
  create_duration = "45s"

  depends_on = [azurerm_role_assignment.acr_pull]
}