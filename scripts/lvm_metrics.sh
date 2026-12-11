#!/bin/bash
OUT=/var/lib/prometheus/node-exporter/lvm.prom
TMP="$OUT.$$"
mkdir -p "$(dirname "$OUT")"
{
  lvs --noheadings --nosuffix --units b -o data_percent,metadata_percent,lv_size pve/data \
    | awk '{print "lvm_thin_data_percent "$1"\nlvm_thin_meta_percent "$2"\nlvm_thin_pool_size_bytes "$3}'
  vgs --noheadings --nosuffix --units b -o vg_free pve | awk '{print "lvm_vg_free_bytes "$1}'
  lvs --noheadings --nosuffix --units b -o lv_name,lv_size,data_percent pve \
    | awk '$3!="" && $1!="data" {print "lvm_thin_lv_size_bytes{lv=\""$1"\"} "$2"\nlvm_thin_lv_data_percent{lv=\""$1"\"} "$3}'
} > "$TMP" && mv "$TMP" "$OUT"
