---
title: STM32 Motor Control Docs
type: source
created: 2026-06-28
updated: 2026-06-29
tags: [stm32, esc, motor-control, bldc]
---

# STM32 Motor Control Docs

Consulted sources:

- ST X-CUBE-MCSDK product page: https://www.st.com/en/embedded-software/x-cube-mcsdk.html
- ST STM32 motor-control ecosystem page: https://www.st.com/content/st_com/en/ecosystems/stm32-motor-control-ecosystem.html
- ST STSPIN32G4 product page: https://www.st.com/en/motor-drivers/stspin32g4.html
- ST STSPIN32G4 datasheet: https://www.st.com/resource/en/datasheet/stspin32g4.pdf
- ST STDRIVE101 product page: https://www.st.com/en/power-management/stdrive101.html
- ST EVSPIN32G4 evaluation board: https://www.st.com/en/evaluation-tools/evspin32g4.html
- ST EVSPIN32G4-DUAL evaluation board: https://www.st.com/en/evaluation-tools/evspin32g4-dual.html
- ST STM32G474RE product page: https://www.st.com/en/microcontrollers-microprocessors/stm32g474re.html
- ST STM32G474xB/xC/xE datasheet: https://www.st.com/resource/en/datasheet/stm32g474cb.pdf
- ST STM32H7 series product page: https://www.st.com/en/microcontrollers-microprocessors/stm32h7-series.html
- ST STM32H743/753 product page: https://www.st.com/en/microcontrollers-microprocessors/stm32h743-753.html
- ST STM32H742/743/753 datasheet: https://www.st.com/resource/en/datasheet/stm32h743vi.pdf
- ST STM32 open pin data repository: https://github.com/STMicroelectronics/STM32_open_pin_data
- ST MC Workbench wiki: https://wiki.st.com/stm32mcu/wiki/STM32MotorControl:STM32_MC_Workbench
- ST MCSDK FAQ: https://wiki.st.com/stm32mcu/wiki/STM32MotorControl:Frequently_Asked_Questions
- ST UM3027, MCSDK Workbench user manual: https://www.st.com/resource/en/user_manual/um3027-how-to-use-stm32-motor-control-sdk-v60-workbench-stmicroelectronics.pdf
- ST UM3042, MCSDK 6-step firmware library: https://www.st.com/resource/en/user_manual/um3042-stm32-motor-control-sdk-6step-firmware-library-stmicroelectronics.pdf

## Takeaways

- ST's MCSDK includes firmware libraries and Motor Control Workbench for configuring motor-control projects.
- The MCSDK covers PMSM/BLDC control, including FOC and 6-step/trapezoidal control paths depending on library and configuration.
- STSPIN32G4 remains a lower-integration-risk controller/gate-driver candidate for learning and simpler single-channel prototypes because it combines an STM32G431-class motor-control MCU, 3-phase gate driver, power management, and analog protection/sensing support in one device.
- The active local custom ESC spec now uses a separate `STM32G474VET6` plus external LMG1210 GaN half-bridge drivers instead of STSPIN32G4. This gives more direct control over the GaN validation architecture but increases schematic, layout, timing, and protection responsibility.
- Neither STSPIN32G4 nor STM32G474 makes a complete 60A ESC by itself. The external FETs, shunts, bus capacitance, PCB layout, thermal path, and protection design determine whether the finished ESC can survive 60A service.
- EVSPIN32G4 is useful as a reference and bench learning board, but it should not be treated as proof of a 60A flight ESC design.
- EVSPIN32G4-DUAL shows ST's intended dual-motor pattern: one STSPIN32G4 plus an external STDRIVE101 gate driver and a second power stage. Its published board rating is a demo-board reference, not a 60A drone ESC target.
- STM32G474/G484-class MCUs are better candidates than STSPIN32G4 for a one-MCU four-motor controller because they provide more ADCs, op-amps, comparators, advanced motor-control timers, and HRTIM resources. A four-motor FOC implementation would still be custom firmware and custom power-stage integration.
- STM32H7-class MCUs add much more CPU and memory headroom, with Cortex-M7 parts around the 480 MHz class and some newer H7 lines higher. That can help a central controller running several FOC loops, observers, telemetry, and diagnostics, but raw clock speed does not remove the need for precise timer/ADC scheduling, external gate drivers, clean current sensing, or high-current PCB design.
- For a compact drone ESC, G4/STSPIN parts remain more directly motor-control-oriented because of their integrated analog, comparators, op-amps, HRTIM, and STSPIN gate-driver integration. H7 is attractive only when compute headroom or system integration is the bottleneck.
- For a one-MCU central 4-motor concept, `STM32G474VET6` in LQFP100 is a practical first package choice. The 100-pin package exposes all 12 HRTIM outputs needed for a 3-PWM-per-motor gate-driver plan while leaving ADC, DShot, fault, SWD, UART, and CAN pins available.
- `STM32G484VET6` is pin-compatible for this planning level and adds AES-related capability, but that does not materially improve an ESC. Prefer G474 unless G484 has better availability or price.
- ST's MCSDK has documented support for dual-drive motors in supported versions/configurations. Treat four independent FOC motors on one MCU as a custom engineering project, not a normal generated MCSDK path.
- The 6-step library is relevant to hobby-style BLDC ESC experiments because it is closer to simple trapezoidal commutation than full FOC.
- MCSDK is useful for learning and bench prototypes, but an FPV quad ESC must also solve DShot input, fast throttle response, desync avoidance, thermal design, EMI, current sensing, and high-current PCB layout.
- [[STM32 Custom ESC]] should start as a single-motor bench validation project, brought up at reduced voltage/current before full 6S testing, not as a 6S 50A-per-motor 4-in-1 aircraft ESC.
