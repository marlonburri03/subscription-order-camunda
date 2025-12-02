# Create Subscription Azure Function

Diese Azure Function erstellt eine neue Azure Subscription über die Azure Management API.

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

### 3. Service Principal erstellen

Der Service Principal benötigt die Berechtigung, Subscriptions zu erstellen:

```bash
az ad sp create-for-rbac --name "subscription-creator" --role "Owner" --scopes /
```

### 4. Lokal testen

```bash
cd app
func start
```

## API Endpunkt

**POST** `/api/create_subscription`

### Request Body

```json
{
  "subscriptionName": "My New Subscription"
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
