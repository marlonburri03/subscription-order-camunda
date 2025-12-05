# Create Subscription Azure Function (Enterprise Agreement)

Diese Azure Function erstellt eine neue Azure Subscription über die Azure Subscription Alias API für **Azure Enterprise Agreement (EA)** Umgebungen.

## Setup

### 1. Abhängigkeiten installieren

```bash
cd app/functions/create_subscription
pip install -r requirements.txt
```

### 2. Environment Variables konfigurieren

Erstelle eine `.env` Datei im `app` Verzeichnis mit folgenden Variablen:

```bash
AZURE_TENANT_ID=<deine-tenant-id>
AZURE_CLIENT_ID=<deine-client-id>
AZURE_CLIENT_SECRET=<dein-client-secret>
```

### 3. Service Principal erstellen und Berechtigungen vergeben

#### Service Principal erstellen:

```bash
az ad sp create-for-rbac --name "ea-subscription-creator"
```

**Wichtig:** Notieren Sie sich die ausgegebenen Werte für `appId`, `password` und `tenant`.

### 4. Erforderliche Berechtigungen

Der Service Principal benötigt **Owner-Rolle auf dem Enrollment Account**. Diese Berechtigung muss von einem **Enterprise Administrator** vergeben werden.

#### Option A: Über Azure Portal (empfohlen)

1. Melden Sie sich als **Enterprise Administrator** im [Azure EA Portal](https://ea.azure.com) an
2. Navigieren Sie zu **Manage** → **Account**
3. Wählen Sie den gewünschten **Enrollment Account** aus
4. Fügen Sie den Service Principal als **Account Owner** hinzu

#### Option B: Über REST API

Der Enterprise Administrator kann die Berechtigung via REST API vergeben:

```bash
# Service Principal Object ID ermitteln
$spObjectId = az ad sp show --id <CLIENT_ID> --query id -o tsv

# Enrollment Account ID ermitteln
$enrollmentAccountId = "<ENROLLMENT_ACCOUNT_ID>"
$billingAccountId = "<BILLING_ACCOUNT_ID>"

# Owner-Rolle zuweisen (muss als Enterprise Admin ausgeführt werden)
az rest --method put \
  --url "https://management.azure.com/providers/Microsoft.Billing/billingAccounts/$billingAccountId/enrollmentAccounts/$enrollmentAccountId/billingRoleAssignments/<GUID>?api-version=2019-10-01-preview" \
  --body "{
    \"properties\": {
      \"principalId\": \"$spObjectId\",
      \"principalTenantId\": \"<TENANT_ID>\",
      \"roleDefinitionId\": \"/providers/Microsoft.Billing/billingAccounts/$billingAccountId/enrollmentAccounts/$enrollmentAccountId/billingRoleDefinitions/a0bcee42-bf30-4d1b-926a-48d21664ef71\"
    }
  }"
```

**Hinweis:** Die Role Definition ID `a0bcee42-bf30-4d1b-926a-48d21664ef71` ist die Standard-ID für die **Subscription Creator** Rolle.

### 5. Billing Account und Enrollment Account IDs ermitteln

```bash
# Als Enterprise Administrator oder Account Owner ausführen
az billing account list
```

Notieren Sie sich die IDs:
- `billingAccountId` (z.B. "1234567")
- `enrollmentAccountId` (z.B. "7654321")

### 6. Lokal testen

```bash
cd app
func start
```

## API Endpunkt

**POST** `/api/create_subscription`

### Request Body

```json
{
  "subscriptionName": "My New Subscription",
  "workload": "Production",
  "billingAccountId": "1234567",
  "enrollmentAccountId": "7654321"
}
```

**Parameter:**
- `subscriptionName` (required): Name der neuen Subscription
- `workload` (optional): "Production" (Standard) oder "DevTest"
- `billingAccountId` (optional): Falls nicht angegeben, wird der erste verfügbare Account verwendet
- `enrollmentAccountId` (optional): Falls nicht angegeben, wird der erste verfügbare Account verwendet

### Response (Success)

```json
{
  "status": "created",
  "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
  "subscriptionName": "My New Subscription",
  "billingScope": "/providers/Microsoft.Billing/billingAccounts/1234567/enrollmentAccounts/7654321",
  "workload": "Production"
}
```

### Response (Pending)

```json
{
  "status": "pending",
  "provisioningState": "Accepted",
  "subscriptionId": "aaaa0a0a-bb1b-cc2c-dd3d-eeeeee4e4e4e",
  "subscriptionName": "My New Subscription",
  "message": "Subscription creation in progress. Check status later."
}
```

### Success Response (200)

```json
{
  "status": "created",
  "subscriptionId": "abc-123-def-456",
  "subscriptionName": "My New Subscription"
}
```

### Error Response (400/500)

```json
{
  "error": "Error message",
  "details": "Detailed error information"
}
```

## Deployment

### Azure Functions Core Tools

```bash
cd app
func azure functionapp publish <your-function-app-name>
```

## Wichtige Hinweise

- Der Service Principal benötigt Owner-Rechte auf Tenant-Level
- Die Subscription-Erstellung kann mehrere Minuten dauern
- Die API gibt sofort eine Response zurück, die tatsächliche Provisionierung läuft asynchron
