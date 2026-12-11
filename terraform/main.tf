locals {
  gateway = "192.168.183.2"

  vms = {
    k3s-master = {
      vm_id     = 201
      cores     = 2
      memory    = 3072
      disk_size = 20
    }
    k3s-worker-01 = {
      vm_id     = 202
      cores     = 2
      memory    = 3072
      disk_size = 20
    }
    srv-linux-01 = {
      vm_id     = 203
      cores     = 1
      memory    = 2048
      disk_size = 15
    }
  }
}

module "vm" {
  source   = "./modules/vm"
  for_each = local.vms

  name       = each.key
  vm_id      = each.value.vm_id
  cores      = each.value.cores
  memory     = each.value.memory
  disk_size  = each.value.disk_size
  ip_address = try(each.value.ip_address, "dhcp")
  gateway    = local.gateway
}
