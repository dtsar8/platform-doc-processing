terraform {
  required_version = ">= 1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
}

variable "resource_group_name" {
  type    = string
  default = "doc-processing-rg"
}

variable "location" {
  type    = string
  default = "westeurope"
}

variable "postgresql_admin_password" {
  type      = string
  sensitive = true
}

resource "azurerm_resource_group" "this" {
  name     = var.resource_group_name
  location = var.location
}

resource "azurerm_container_registry" "this" {
  name                = "docprocessingacr"
  resource_group_name = azurerm_resource_group.this.name
  location            = azurerm_resource_group.this.location
  sku                 = "Basic"
  admin_enabled       = false
}

resource "azurerm_storage_account" "docs" {
  name                     = "docprocessingst"
  resource_group_name      = azurerm_resource_group.this.name
  location                 = azurerm_resource_group.this.location
  account_tier             = "Standard"
  account_replication_type = "LRS"
}

resource "azurerm_storage_container" "raw" {
  name                  = "raw-documents"
  storage_account_id    = azurerm_storage_account.docs.id
  container_access_type = "private"
}

resource "azurerm_postgresql_flexible_server" "this" {
  name                   = "docprocessing-pg"
  resource_group_name    = azurerm_resource_group.this.name
  location               = azurerm_resource_group.this.location
  version                = "16"
  administrator_login    = "docadmin"
  administrator_password = var.postgresql_admin_password
  zone                   = "1"

  storage_mb = 32768
  sku_name   = "B_Standard_B1ms"

  delegated_subnet_id = null
}

resource "azurerm_postgresql_flexible_server_database" "docs" {
  name      = "docs"
  server_id = azurerm_postgresql_flexible_server.this.id
}

output "acr_login_server" {
  value = azurerm_container_registry.this.login_server
}

output "storage_container" {
  value = azurerm_storage_container.raw.name
}
