output "resource_group_name" {
  value = data.azurerm_resource_group.main.name
}

output "vnet_name" {
  value = azurerm_virtual_network.main.name
}

output "location" {
  value = data.azurerm_resource_group.main.location
}