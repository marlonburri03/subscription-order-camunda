variable "web_app_name" {
  description = "The name of the static web app."
  type        = string
}

variable "location" {
  description = "The location for the static web app."
  type        = string
}

variable "resource_group_name" {
  description = "The name of the resource group for the static web app."
  type        = string
}

variable "sku_tier" {
  description = "The SKU tier of the Static Web App. Possible values are Free or Standard."
  type        = string
  default     = "Free"
}

variable "sku_size" {
  description = "The SKU size of the Static Web App. Possible values are Free or Standard."
  type        = string
  default     = "Free"
}

variable "function_app_url" {
  description = "The URL of the Function App backend (used for API_BASE_URL configuration)."
  type        = string
  default     = ""
}

variable "function_app_id" {
  description = "The ID of the Function App to link as backend."
  type        = string
  default     = ""
}

variable "environment" {
  description = "The environment name (dev, staging, production)."
  type        = string
  default     = "dev"
}

variable "simulation_mode" {
  description = "Whether to enable simulation mode for testing."
  type        = string
  default     = "true"
}

variable "tags" {
  description = "A map of tags to assign to the static web app."
  type        = map(string)
  default     = {}
}
