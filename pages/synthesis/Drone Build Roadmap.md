---
title: Drone Build Roadmap
type: synthesis
created: 2026-06-28
updated: 2026-06-29
sources: ["[[src-quadbee-v1-bom]]", "[[src-expresslrs-official-docs]]", "[[src-faa-us-drone-rules]]", "[[src-esc-design-spec]]"]
tags: [roadmap, build, drone]
---

# Drone Build Roadmap

This roadmap keeps the aircraft build separate from the custom ESC project. That gives you one known-good drone baseline before changing the riskiest electronics.

## Phase 1 - Confirm The Build

- Decide whether the first build is Betaflight FPV or autopilot-oriented.
- Verify exact receiver, VTX, battery, and frame listings.
- Decide LiPo-first or Li-ion-first.
- Confirm tools and safety setup.

## Phase 2 - Mechanical Assembly

- Build [[Mark 4 7 Inch Frame]].
- Mount [[SpeedyBee F405 V3 Stack]].
- Mount [[EMAX ECO II 2807 1300KV]] motors.
- Dry-fit camera, VTX, GPS, receiver, antennas, and battery.
- Print only the mounts needed for clean antenna/GPS/camera installation.

## Phase 3 - Electrical Assembly

- Solder XT60 lead, capacitor if required, and motors.
- Wire [[ExpressLRS Nano Receiver 915MHz]] to CRSF UART.
- Wire [[Beitian BN-220 GPS]] to a UART.
- Wire camera/VTX and OSD path.
- Do continuity and polarity checks before battery power.

## Phase 4 - Firmware And Bench Tests

- Configure Betaflight target.
- Configure receiver, modes, OSD, GPS, VTX table/control, failsafe, and motor protocol.
- Bind [[RadioMaster Bandit Micro ELRS 915MHz]] to the receiver.
- Test failsafe with props removed.
- Test motor order/direction with props removed.

## Phase 5 - First Flights

- Short hover only.
- Land and check motors, ESC, VTX, battery, GPS, and fasteners.
- Expand to gentle line-of-sight flights.
- Add GPS rescue tests only after baseline flight is stable.
- Add endurance and range tests last.

## Phase 6 - Custom ESC Bench Track

- Start [[STM32 Custom ESC]] as a single-motor GaN validation project.
- Bring it up at reduced voltage/current before full 6S operation.
- Keep it isolated from flight testing until proven.
- Do not replace the commercial ESC until the custom ESC has survived repeated controlled load tests.
