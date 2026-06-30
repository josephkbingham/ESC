---
title: Component Vendor Specs
type: source
created: 2026-06-28
updated: 2026-06-28
tags: [components, specs, bom]
---

# Component Vendor Specs

Consulted sources:

- SpeedyBee F405 V3 BLS 50A stack: https://www.speedybee.com/speedybee-f405-v3-bls-50a-30x30-fc-esc-stack/
- SpeedyBee F405 V3 downloads: https://www.speedybee.com/f405-v3-50a-stack-download/
- RadioMaster Bandit Micro ELRS module: https://radiomasterrc.com/products/bandit-micro-expresslrs-rf-module
- RadioMaster TX12 Mark II: https://radiomasterrc.com/products/tx12-mark-ii-radio-controller
- RadioMaster Bandit BR1 receiver as a comparable 915 MHz nano receiver reference: https://radiomasterrc.com/products/bandit-br1-expresslrs-receiver
- EMAX ECO II 2807: https://emaxmodel.com/products/emax-eco-ii-series-2807-1300kv-1700kv-1500kv-brushless-motor-for-rc-drone-fpv-racing
- HQProp 7x3.5x3: https://www.hqprop.com/https-hqprop-7x35x3-light-grey-2cw2ccw-poly-carbonate-p0320.html
- GEPRC Mark4 frame: https://geprc.com/product/gep-mark4-frame/
- AKK Race Ranger VTX: https://www.akktek.com/akk-race-ranger-n-a-for-us-customer.html
- Beitian BN-220 product information: https://store.beitian.com/blogs/news/beitian-gps-module-original-manufacturer-bn-880-bn-180-bn-220-um982-zep-f9p
- ArduPilot Beitian BN-220 integration page: https://ardupilot.org/copter/docs/common-beitian-gps.html
- Caddx Ratel 2 manual mirror: https://fpvitem.de/wp-content/uploads/2021/06/caddx-ratel-2-manual.pdf

## Takeaways

- [[SpeedyBee F405 V3 Stack]]: official SpeedyBee data lists the BLS 50A 4-in-1 ESC as 3-6S, 50A x4 continuous, DShot300/600, BLHeli_S JH-50, with current sensor support but no ESC telemetry.
- [[RadioMaster Bandit Micro ELRS 915MHz]]: official RadioMaster data lists FCC915, SX1276, 25-200 Hz refresh, up to 1 W output, and compatibility with TX12 Mark II style micro module bays.
- [[RadioMaster TX12 Mark II]]: official RadioMaster data lists the ELRS version as 2.400-2.480 GHz internal ELRS. It therefore does not directly bind to a 915 MHz receiver without an external 915 MHz module.
- [[EMAX ECO II 2807 1300KV]]: official EMAX page confirms 2807 ECO II motor family and 19 x 19 mm mounting pattern. Verify exact 1300KV thrust/current table before final prop and battery choice.
- [[HQProp 7035 7x3.5x3]]: official HQProp data lists 7 inch diameter, 3.5 pitch, 3 blades, polycarbonate, 5 mm shaft, and about 8.8 g per prop.
- [[Mark 4 7 Inch Frame]]: GEPRC/TBS data for GEP-Mark4-7 lists 295 mm wheelbase, 7 inch prop support, and 5 mm arms.
- [[Beitian BN-220 GPS]]: Beitian and ArduPilot references list multi-GNSS support, 72 channels, and NMEA/UBX output. Verify wiring voltage and UART protocol in the module batch you buy.
- [[AKK Race Ranger VTX]]: listed as a high-power 5.8 GHz analog VTX with SmartAudio and multiple power levels. Verify US/international version and legal output limits before use.

