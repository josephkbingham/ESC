---
title: SpeedyBee F405 V3 Stack
type: entity
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]", "[[src-betaflight-dshot-docs]]"]
tags: [flight-controller, esc, speedybee]
---

# SpeedyBee F405 V3 Stack

The [[SpeedyBee F405 V3 Stack]] is the BOM's combined flight-controller and 4-in-1 ESC stack. It is the fastest path to a first working aircraft because it avoids building a custom power stage before the airframe is proven.

## Role

- Runs the flight firmware and sensor fusion.
- Receives commands from [[ExpressLRS Nano Receiver 915MHz]] over CRSF.
- Drives the ESC over DShot.
- Provides UARTs for [[Beitian BN-220 GPS]], VTX control, receiver telemetry, and optional peripherals.
- Measures battery voltage and current for OSD, warnings, and return planning.

## Additional Inputs

Additional sensors should connect to the flight-controller side, not the ESC side. The stack can accept extra inputs only when a free UART/I2C/ADC pad exists, the electrical levels match, and the firmware supports the sensor protocol. See [[Sensors and Lidar]].

## ESC Notes

The vendor-spec source lists the BLS 50A ESC as 3-6S, 50A x4 continuous, BLHeli_S JH-50, DShot300/600, current sensor, and no ESC telemetry. If true for the purchased stack, RPM filtering that requires bidirectional DShot may require compatible ESC firmware and configuration verification.

For the BOM's [[EMAX ECO II 2807 1300KV]] motors on 6S and [[HQProp 7035 7x3.5x3]] props, this is a minimum acceptable ESC rating, not a huge-margin rating. A separate replacement ESC would ideally be 60A x4 or better.

## Compatibility Checks

- Confirm mounting pattern against [[Mark 4 7 Inch Frame]].
- Confirm battery lead polarity before plugging in.
- Confirm UART allocation before soldering receiver, GPS, and VTX control.
- Confirm motor order and direction in Betaflight with props removed.
- Confirm current sensor scaling before trusting mAh consumed.

## Related

- [[Flight Controller and Firmware]]
- [[ESCs and DShot]]
- [[Sensors and Lidar]]
- [[Telemetry]]
- [[Build Safety and Bring-Up]]
- [[STM32 Custom ESC]]
