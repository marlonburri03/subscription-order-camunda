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

variable "tags" {
  description = "A map of tags to assign to the static web app."
  type        = map(string)
  default     = {}
}