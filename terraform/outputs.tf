output "vm_ips" {
  value = { for name, vm in module.vm : name => vm.ipv4_addresses }
}
