# Terraform Dokumentation

> 📍 **Navigation**: [← Hauptdokumentation](../README.md) · [Umsetzung](../README.md#5-umsetzung) · [5.3.2 Infrastructure as Code](../README.md#532-infrastructure-as-code)

## Was macht dieser Code?

Der Code baut die komplette Infrastruktur für Camunda in Azure auf. Der Container läuft dabei in einem privaten Netzwerk und ist nur über den Application Gateway erreichbar.

## Komponenten

### Resource Group
Hier werden alle Ressourcen erstellt:
- Name: `rg-camunda-dev-ne-01`
- Region: North Europe

### Virtual Network (VNet)
Ein privates Netzwerk für die Container Instance:
- **Subnet für Container**: `10.20.7.0/26` (64 IPs) mit Delegation für Container Instances.
- **Default Subnet**: `10.20.7.64/26` (64 IPs) für zukünftige Ressourcen.

Das VNet-Peering zum Connectivity VNet mit dem Application Gateway wird in einem zentralen Repository der Firma gemacht.

### Container Registry
Eine private Container Registry für Docker Images:
- Name: `acrCamundaDev01`
- SKU: Basic
- Admin-Zugriff aktiviert

### Container Instance
Die Camunda-Anwendung läuft in einem Azure Container:
- **Name**: `camunda-container`
- **Image**: `camunda-bpm-platform:latest` (aus der Container Registry)
- **Port**: 8080
- **IP-Typ**: Private IP (im VNet)
- **Ressourcen**: 1 CPU, 1.5 GB RAM

### Managed Identity
Eine Azure Managed Identity für sichere Authentifizierung:
- Ermöglicht dem Container, auf die Registry zuzugreifen
- Wird automatisch mit `AcrPull`-Berechtigung ausgestattet

### Private DNS Zone
Die Zone `camunda.internal` löst `app.camunda.internal` zur Container-IP auf. Dadurch kann der Application Gateway den Container über einen festen Namen erreichen, auch wenn sich die IP mal ändert.

## Code-Struktur

```
bin/
├── main.tf              # Hauptfile - ruft alle Module auf
├── variables.tf         # Variable declarations
├── terraform.tfvars     # Konkrete Werte
├── outputs.tf           # Outputs für VNet Peering
└── modules/
    ├── resource_group/  
    ├── vnet/           
    ├── container/      
    ├── private_dns/    
    └── role_assignment/ 
```

## Was muss im Connectivity-Repo passieren?

### VNet Peering

```hcl
resource "azurerm_virtual_network_peering" "connectivity_to_camunda" {
  name                      = "peer-connectivity-to-camunda"
  resource_group_name       = var.connectivity_rg
  virtual_network_name      = var.connectivity_vnet
  remote_virtual_network_id = "<vnet_id aus Output>"
  
  allow_virtual_network_access = true
  allow_forwarded_traffic      = true
}
```

### DNS Zone Link

Wichtig: Das Connectivity-VNet muss auch mit der DNS Zone verbunden werden, sonst kann das App Gateway den Namen nicht auflösen.

```hcl
resource "azurerm_private_dns_zone_virtual_network_link" "connectivity" {
  name                  = "connectivity-link"
  resource_group_name   = "rg-camunda-dev-ne-01"
  private_dns_zone_name = "camunda.internal"
  virtual_network_id    = "<connectivity-vnet-id>"
  registration_enabled  = false
}
```

### Application Gateway Backend

```hcl
backend_address_pool {
  name  = "camunda-backend-pool"
  fqdns = ["app.camunda.internal"]
}

backend_http_settings {
  name                  = "camunda-http-settings"
  port                  = 8080
  protocol              = "Http"
  cookie_based_affinity = "Disabled"
}
```

## Commands

```bash
terraform init
terraform plan
terraform apply
terraform output
```

## Wichtig

- Die Container-IP ist nicht fix. Wenn der Container neu startet, kann sich die IP ändern. Der DNS-Name `app.camunda.internal` zeigt aber immer auf die aktuelle IP.
- Das Connectivity-VNet muss auch mit der Private DNS Zone verbunden werden, sonst funktioniert die Namensauflösung nicht.
- Von außen ist der Container nicht erreichbar, nur über das Application Gateway.