output "private_dns_zone_id" {
  description = "The ID of the private DNS zone."
  value       = azurerm_private_dns_zone.camunda.id
}

output "private_dns_zone_name" {
  description = "The name of the private DNS zone."
  value       = azurerm_private_dns_zone.camunda.name
}

output "dns_record_fqdn" {
  description = "The FQDN of the DNS A record (for Application Gateway backend pool)."
  value       = "${azurerm_private_dns_a_record.camunda.name}.${azurerm_private_dns_zone.camunda.name}"
}

output "container_fqdn" {
  description = "The full FQDN to access the container via private DNS."
  value       = "${var.dns_record_name}.${var.private_dns_zone_name}"
}
