// gitlab CI/CD Override Configuration
// this file enables public access to Key Vault for GitLab.com runners
// Usage in GitLab CI: tofu apply -var-file="terraform.tfvars" -var-file="gitlab.tfvars"

// enable public access for gitLab.com dynamic runners
key_vault_public_access_enabled = true