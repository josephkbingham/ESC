---
title: STM32G474 4 Motor ESC Pinout
type: concept
created: 2026-06-28
updated: 2026-06-29
sources: ["[[src-stm32-motor-control-docs]]", "[[src-esc-design-spec]]"]
tags: [stm32, esc, motor-control, pcb, pinout]
---

# STM32G474 4 Motor ESC Pinout

This is an older resource-budget study for a central four-motor ESC controller. It is not the active schematic target. The active custom ESC spec is the single-motor 6S GaN validation design in [[STM32 Custom ESC]].

Use `STM32G474VET6` for the one-MCU four-motor concept. It is the 100-pin LQFP, 512 KB flash variant of the G474 family. It has the motor-control peripherals needed for a serious central controller: 170 MHz Cortex-M4, HRTIM, five ADCs, six op-amps, seven comparators, CORDIC, FMAC, FDCAN, and enough package pins to expose the important functions.

Do not choose `STM32G484VET6` unless it is cheaper or easier to buy. It is pin-compatible for this planning level and adds AES-related capability, but that does not improve the ESC.

## Design Assumptions

This pinout assumes:

- one central `STM32G474VET6`
- four external 3-phase gate drivers, such as STDRIVE101-class devices
- 3-PWM gate-driver control, not 6-PWM high/low control
- each gate driver's phase-enable pins are tied together per motor and driven by one MCU enable/standby GPIO
- two amplified phase-current ADC inputs per motor
- DShot input from the flight controller on four separate signal lines
- no USB, because the 12 HRTIM outputs consume `PA11`
- debug through SWD and UART
- optional CAN telemetry/config on FDCAN3; this consumes debug-related pins, so keep SWD only and do not rely on full JTAG/SWO

If the gate driver requires six independent high/low PWM inputs per motor, this pinout is not enough. In that case, use one controller per motor or move to a larger architecture.

## ADC Plan

Baseline ADC inputs:

- 8 phase-current inputs: 2 per motor
- 1 DC bus voltage input
- 1 DC bus current input
- 4 MOSFET/board temperature inputs
- 1 controller board temperature input
- spare ADC inputs for optional third current sensors or test points

The G474 has five ADCs, not eight simultaneous ADCs. A four-motor FOC firmware must schedule ADC conversions carefully with HRTIM triggers, possibly stagger PWM carriers, and prove that each motor's current samples are taken in a clean part of the PWM cycle. This table is a pin allocation, not a timing proof.

## PWM Assignment

| Motor | Phase U | Phase V | Phase W |
| --- | --- | --- | --- |
| M1 | `PA8` / `HRTIM1_CHA1` | `PA9` / `HRTIM1_CHA2` | `PA10` / `HRTIM1_CHB1` |
| M2 | `PA11` / `HRTIM1_CHB2` | `PB12` / `HRTIM1_CHC1` | `PB13` / `HRTIM1_CHC2` |
| M3 | `PB14` / `HRTIM1_CHD1` | `PB15` / `HRTIM1_CHD2` | `PC8` / `HRTIM1_CHE1` |
| M4 | `PC9` / `HRTIM1_CHE2` | `PC6` / `HRTIM1_CHF1` | `PC7` / `HRTIM1_CHF2` |

## Current Sense Assignment

| Motor | Current U | Current V | Current W |
| --- | --- | --- | --- |
| M1 | `PC0` / `ADC1_IN6` | `PC1` / `ADC2_IN7` | optional `PE8` test input |
| M2 | `PC2` / `ADC1_IN8` | `PC3` / `ADC2_IN9` | optional `PE9` test input |
| M3 | `PE10` / `ADC3_IN14` | `PE11` / `ADC4_IN15` | optional `PE12` test input |
| M4 | `PD10` / `ADC3_IN7` | `PD11` / `ADC4_IN8` | optional `PE13` test input |

Use external current-sense amplifiers for this plan. The internal op-amps are useful, but there are not enough internal op-amps to comfortably handle eight phase-current channels plus a clean 60A layout.

## Control And Debug Assignment

| Function         | Pin           | Peripheral                                                     |
| ---------------- | ------------- | -------------------------------------------------------------- |
| DShot M1         | `PD12`        | `TIM4_CH1`                                                     |
| DShot M2         | `PD13`        | `TIM4_CH2`                                                     |
| DShot M3         | `PD14`        | `TIM4_CH3`                                                     |
| DShot M4         | `PD15`        | `TIM4_CH4`                                                     |
| M1 nFAULT        | `PA12`        | `HRTIM1_FLT1`                                                  |
| M2 nFAULT        | `PA15`        | `HRTIM1_FLT2`                                                  |
| M3 nFAULT        | `PB10`        | `HRTIM1_FLT3`                                                  |
| M4 nFAULT        | `PB11`        | `HRTIM1_FLT4`                                                  |
| Global fault     | `PB0`         | `HRTIM1_FLT5`                                                  |
| Spare fault      | `PC10`        | `HRTIM1_FLT6`                                                  |
| M1 driver enable | `PD0`         | GPIO output                                                    |
| M2 driver enable | `PD1`         | GPIO output                                                    |
| M3 driver enable | `PD2`         | GPIO output                                                    |
| M4 driver enable | `PD3`         | GPIO output                                                    |
| Debug UART TX    | `PD8`         | `USART3_TX`                                                    |
| Debug UART RX    | `PD9`         | `USART3_RX`                                                    |
| CAN RX           | `PB3`         | `FDCAN3_RX`; optional, conflicts with SWO/JTAG-style debug use |
| CAN TX           | `PB4`         | `FDCAN3_TX`; optional, conflicts with JTAG-style debug use     |
| SWDIO            | `PA13`        | SWD                                                            |
| SWCLK            | `PA14`        | SWD                                                            |
| Reset            | `PG10-NRST`   | NRST                                                           |
| BOOT0            | `PB8-BOOT0`   | pull down, test pad                                            |
| HSE input        | `PF0-OSC_IN`  | external clock/crystal                                         |
| HSE output       | `PF1-OSC_OUT` | external crystal                                               |

## Full LQFP100 Pin Disposition

Verify this in STM32CubeMX before schematic release. The source for the package pin data is ST's `STM32_open_pin_data` CubeMX-derived XML for `STM32G474V(B-C-E)Tx`.

| Pin | MCU pin | Planned use |
| ---: | --- | --- |
| 1 | `PE2` | Spare GPIO / TIM3_CH1 / SPI4_SCK |
| 2 | `PE3` | Spare GPIO / TIM3_CH2 / SPI4_NSS |
| 3 | `PE4` | Spare GPIO / TIM3_CH3 |
| 4 | `PE5` | Spare GPIO / TIM3_CH4 / SPI4_MISO |
| 5 | `PE6` | Spare GPIO / SPI4_MOSI |
| 6 | `VBAT` | VBAT backup supply, tie per reference if unused |
| 7 | `PC13` | Spare GPIO, low-speed only / possible input |
| 8 | `PC14-OSC32_IN` | Optional LSE crystal in, otherwise leave per ST guidance |
| 9 | `PC15-OSC32_OUT` | Optional LSE crystal out, otherwise leave per ST guidance |
| 10 | `PF9` | Spare GPIO / TIM15_CH1 |
| 11 | `PF10` | Spare GPIO / TIM15_CH2 |
| 12 | `PF0-OSC_IN` | HSE crystal/clock input |
| 13 | `PF1-OSC_OUT` | HSE crystal output |
| 14 | `PG10-NRST` | NRST reset pin with pull-up/debug header |
| 15 | `PC0` | M1 phase-current U amp output, `ADC1_IN6` |
| 16 | `PC1` | M1 phase-current V amp output, `ADC2_IN7` |
| 17 | `PC2` | M2 phase-current U amp output, `ADC1_IN8` |
| 18 | `PC3` | M2 phase-current V amp output, `ADC2_IN9` |
| 19 | `PF2` | Spare GPIO / I2C2_SMBA |
| 20 | `PA0` | Battery/DC bus voltage sense, `ADC1_IN1` |
| 21 | `PA1` | DC bus current sense, `ADC2_IN2` |
| 22 | `PA2` | M1 MOSFET/board NTC, `ADC1_IN3` |
| 23 | `VSS` | VSS ground |
| 24 | `VDD` | VDD 3.3 V |
| 25 | `PA3` | M2 MOSFET/board NTC, `ADC1_IN4` |
| 26 | `PA4` | M3 MOSFET/board NTC, `ADC2_IN17` |
| 27 | `PA5` | M4 MOSFET/board NTC, `ADC2_IN13` |
| 28 | `PA6` | Board/controller NTC, `ADC2_IN3` |
| 29 | `PA7` | Spare ADC/test input, `ADC2_IN4` |
| 30 | `PC4` | Spare ADC, `ADC2_IN5` / USART1_TX |
| 31 | `PC5` | Spare ADC, `ADC2_IN11` / USART1_RX |
| 32 | `PB0` | Global hardware fault input, `HRTIM1_FLT5` |
| 33 | `PB1` | Spare ADC / OPAMP3_VOUT / LPUART1_RTS |
| 34 | `PB2` | Spare ADC, `ADC2_IN12` |
| 35 | `VSSA` | Analog ground |
| 36 | `VREF+` | ADC reference input / VREFBUF_OUT |
| 37 | `VDDA` | Analog supply |
| 38 | `PE7` | Spare ADC, `ADC3_IN4` |
| 39 | `PE8` | Optional M1 third-current/test ADC, `ADC3/4/5_IN6` |
| 40 | `PE9` | Optional M2 third-current/test ADC, `ADC3_IN2` |
| 41 | `PE10` | M3 phase-current U amp output, `ADC3_IN14` |
| 42 | `PE11` | M3 phase-current V amp output, `ADC4_IN15` |
| 43 | `PE12` | Optional M3 third-current/test ADC, `ADC3/4/5_IN16` |
| 44 | `PE13` | Optional M4 third-current/test ADC, `ADC3_IN3` |
| 45 | `PE14` | Spare ADC, `ADC4_IN1` |
| 46 | `PE15` | Spare ADC, `ADC4_IN2` / USART3_RX |
| 47 | `PB10` | M3 gate-driver nFAULT, `HRTIM1_FLT3` |
| 48 | `VSS` | VSS ground |
| 49 | `VDD` | VDD 3.3 V |
| 50 | `PB11` | M4 gate-driver nFAULT, `HRTIM1_FLT4` |
| 51 | `PB12` | M2 PWM V to gate driver, `HRTIM1_CHC1` |
| 52 | `PB13` | M2 PWM W to gate driver, `HRTIM1_CHC2` |
| 53 | `PB14` | M3 PWM U to gate driver, `HRTIM1_CHD1` |
| 54 | `PB15` | M3 PWM V to gate driver, `HRTIM1_CHD2` |
| 55 | `PD8` | Debug UART TX, `USART3_TX` |
| 56 | `PD9` | Debug UART RX, `USART3_RX` |
| 57 | `PD10` | M4 phase-current U amp output, `ADC3_IN7` |
| 58 | `PD11` | M4 phase-current V amp output, `ADC4_IN8` |
| 59 | `PD12` | DShot input M1, `TIM4_CH1` |
| 60 | `PD13` | DShot input M2, `TIM4_CH2` |
| 61 | `PD14` | DShot input M3, `TIM4_CH3` |
| 62 | `PD15` | DShot input M4, `TIM4_CH4` |
| 63 | `VSS` | VSS ground |
| 64 | `VDD` | VDD 3.3 V |
| 65 | `PC6` | M4 PWM V to gate driver, `HRTIM1_CHF1` |
| 66 | `PC7` | M4 PWM W to gate driver, `HRTIM1_CHF2` |
| 67 | `PC8` | M3 PWM W to gate driver, `HRTIM1_CHE1` |
| 68 | `PC9` | M4 PWM U to gate driver, `HRTIM1_CHE2` |
| 69 | `PA8` | M1 PWM U to gate driver, `HRTIM1_CHA1` |
| 70 | `PA9` | M1 PWM V to gate driver, `HRTIM1_CHA2` |
| 71 | `PA10` | M1 PWM W to gate driver, `HRTIM1_CHB1` |
| 72 | `PA11` | M2 PWM U to gate driver, `HRTIM1_CHB2`; USB not available in this plan |
| 73 | `PA12` | M1 gate-driver nFAULT, `HRTIM1_FLT1` |
| 74 | `VSS` | VSS ground |
| 75 | `VDD` | VDD 3.3 V |
| 76 | `PA13` | SWDIO debug/programming |
| 77 | `PA14` | SWCLK debug/programming |
| 78 | `PA15` | M2 gate-driver nFAULT, `HRTIM1_FLT2`; disable JTAG, keep SWD |
| 79 | `PC10` | Spare hardware fault input, `HRTIM1_FLT6` / UART4_TX |
| 80 | `PC11` | Spare GPIO / UART4_RX / HRTIM EEV |
| 81 | `PC12` | Spare GPIO / UART5_TX / HRTIM EEV |
| 82 | `PD0` | M1 gate-driver enable/standby GPIO |
| 83 | `PD1` | M2 gate-driver enable/standby GPIO |
| 84 | `PD2` | M3 gate-driver enable/standby GPIO |
| 85 | `PD3` | M4 gate-driver enable/standby GPIO |
| 86 | `PD4` | Spare GPIO / USART2_RTS |
| 87 | `PD5` | Spare GPIO / USART2_TX |
| 88 | `PD6` | Spare GPIO / USART2_RX |
| 89 | `PD7` | Spare GPIO / USART2_CK |
| 90 | `PB3` | FDCAN3_RX / optional telemetry CAN; do not use SWO/JTAG here |
| 91 | `PB4` | FDCAN3_TX / optional telemetry CAN; do not use JTAG here |
| 92 | `PB5` | Spare GPIO / SPI1_MOSI |
| 93 | `PB6` | Spare GPIO / USART1_TX |
| 94 | `PB7` | Spare GPIO / USART1_RX |
| 95 | `PB8-BOOT0` | BOOT0 strap/test pad; pull down for normal boot |
| 96 | `PB9` | Spare GPIO / FDCAN1_TX / I2C1_SDA |
| 97 | `PE0` | Spare GPIO / USART1_TX |
| 98 | `PE1` | Spare GPIO / USART1_RX |
| 99 | `VSS` | VSS ground |
| 100 | `VDD` | VDD 3.3 V |

## Related

- [[STM32 Custom ESC]]
- [[ESCs and DShot]]
- [[Motors and Propellers]]
