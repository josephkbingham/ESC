---
title: Motors and Propellers
type: concept
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-bom]]", "[[src-component-vendor-specs]]"]
tags: [motor, propeller, powertrain]
---

# Motors and Propellers

The BOM pairs [[EMAX ECO II 2807 1300KV]] motors with [[HQProp 7035 7x3.5x3]] props on 6S. This is a high-inertia 7 inch powertrain and should be tuned conservatively.

## Analysis Of The BOM Pairing

My read: this is a reasonable but moderately demanding 7 inch setup.

The [[EMAX ECO II 2807 1300KV]] motor size makes sense for a 7 inch 6S aircraft. A 2807 stator has enough torque for larger props, and 1300KV on 6S is in the normal range for long-range/heavier FPV quads. At 6S nominal voltage, no-load speed is roughly `22.2 V * 1300 KV = 28,860 RPM`; at full charge it is roughly `25.2 V * 1300 KV = 32,760 RPM`. Actual loaded RPM is lower.

The [[HQProp 7035 7x3.5x3]] is the more aggressive part of the pair. A 7 inch tri-blade gives better grip, braking, wind authority, and payload control than a lower-blade-count endurance prop, but it also costs more current, noise, and motor heat.

## Verdict

Use this motor/prop pair as the first baseline if the goal is a controllable 7 inch FPV/payload-capable build.

Do not assume it is the best endurance setup. If the goal becomes maximum range or Li-ion cruising, test a lighter/lower-load prop later, likely a 7 inch bi-blade or lower-pitch option. Change only one variable at a time.

## Battery Fit

- With 6S LiPo: this pairing is more appropriate because LiPo can handle higher bursts.
- With 6S2P Li-ion: be more careful. Tri-blade props can ask for more current than endurance cells like to provide, especially during climbs, wind, or payload flights.

If motor temperature, ESC temperature, or voltage sag is high, reduce load before chasing tuning: lower pitch, fewer blades, lighter payload, or less aggressive throttle limits.

## ESC Amp Requirement

For these motors on 6S, treat `50A per motor/channel` as the minimum practical ESC rating. A `60A per motor/channel` ESC is the better target if buying a separate ESC or designing a custom one, especially with 7 inch tri-blades, payload, hot weather, or aggressive throttle.

For a 4-in-1 ESC, the amp rating is per channel, not total. A "50A 4-in-1" means roughly `50A x 4`, one 50A ESC channel for each motor.

Recommendation:

- minimum: 6S-capable `50A x4` ESC
- preferred: 6S-capable `60A x4` ESC
- custom ESC design target: at least `60A continuous` and `80A+ burst` per motor channel, with real thermal testing

The BOM's [[SpeedyBee F405 V3 Stack]] is rated by SpeedyBee as `50A x4` continuous and `55A` burst for 5 seconds. That is acceptable as a baseline, but it is not a large-margin choice for hard 7 inch tri-blade flying.

## What To Watch

- Motor temperature after hover and punch-out.
- Vibration in blackbox logs.
- Prop wash and oscillation on descents.
- Battery sag at full throttle.
- ESC temperature.
- Mount screw length.

## Prop Tradeoffs

Tri-blade 7 inch props offer grip and authority, but they draw more current than lower-blade-count endurance props. Once the drone is stable, endurance testing can compare 2-blade and 3-blade props with the same battery and flight profile.

## Practical Rule

Do not optimize props during first bring-up. First make the aircraft mechanically sound, electrically reliable, and safe to fly. Then test prop variants one change at a time.

## Related

- [[Batteries and Power Budget]]
- [[ESCs and DShot]]
- [[Build Safety and Bring-Up]]
