# LD2412 Integration for SmartHomeShop.io

> [!IMPORTANT]
> This repository is deprecated and archived. Current SmartHomeShop firmware
> uses ESPHome's native LD2412 component directly; no supported product depends
> on code from this repository.

## Current implementation

UltimateSensor, UltimateSensor Mini, CeilSense and WallSense firmware that use
an LD2412 configure the native ESPHome `ld2412` component in their own product
repository. This keeps the firmware aligned with ESPHome updates and avoids a
second, diverging LD2412 implementation.

Use the official [ESPHome LD2412 documentation](https://esphome.io/components/sensor/ld2412/)
for configuration details.

## Repository status

- Read-only historical repository
- No new firmware releases are planned here
- No production SmartHomeShop dependency should reference this repository
- Product-specific LD2412 changes belong in the corresponding product firmware
  repository

The commit history remains available for reference.
