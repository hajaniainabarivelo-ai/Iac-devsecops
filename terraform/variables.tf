variable "proxmox_endpoint" {
  type        = string
  description = "URL de l'API Proxmox"
}

variable "proxmox_api_token" {
  type        = string
  description = "Token API au format utilisateur@realm!nom=secret"
  sensitive   = true
}
