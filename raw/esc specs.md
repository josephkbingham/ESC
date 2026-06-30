Project Specification — 6S GaN Single-Motor ESC
Project Overview
Status: Draft / schematic-ready constraints captured
Device: Single-channel validation ESC for one 3-phase BLDC quadcopter motor.
Input: 6S LiPo, 25.2 V fully charged.
Power target: 60 A motor-channel target; continuous/burst rating still to be confirmed.
Power stage: 100 V EPC2302 GaN FETs in a 3-phase inverter.
Gate drivers: Three TI LMG1210 half-bridge drivers.
Control: STM32G474VET6 motor-control MCU running field-oriented control (FOC).
Motor target: 1300 KV quadcopter motor.
PWM/control rate: 48 kHz center-aligned PWM and 48 kHz FOC current loop.
Intended Use
Single-channel validation ESC to de-risk GaN switching, current sensing, STM32G4 ADC/PWM timing, FOC firmware, DShot input, and thermal/layout strategy before any multi-motor scaling.
High-current, high-dv/dt layout, thermal design, and protection are first-order design constraints.
What the Device Should Do
Drive one 3-phase BLDC motor from a 6S battery bus.
Accept DShot300 first and target DShot600 after bring-up.
Run sensorless FOC with synchronized inline phase-current feedback into STM32G474 ADCs.
Provide fast hardware shutdown for overcurrent, gate-driver faults, undervoltage, and thermal faults.
Provide telemetry-ready measurements for voltage, current, temperature, and faults.
Main Features
One 3-phase GaN inverter channel using six EPC2302 100 V GaN FETs.
Three TI LMG1210 half-bridge gate drivers.
STM32G474VET6 in LQFP-100 package.
Three 0.5 mΩ inline phase shunts, one per phase.
Three INA241A2 current-sense amplifiers, 20 V/V gain, enhanced PWM rejection.
48 kHz center-aligned PWM.
48 kHz FOC current loop.
DShot300 first; DShot600 target.
DC bus voltage feedback.
DC bus current feedback if ADC/resource/layout budget allows.
Optional phase-voltage feedback for observer/diagnostics.
NTC thermal monitoring near the power stage.
System Architecture
Diagram

Flight Controller<br/>DShot300 first<br/>DShot600 target
STM32G474VET6<br/>48kHz FOC
3x TI LMG1210<br/>Half-Bridge Drivers
6S LiPo<br/>8 AWG Pigtail<br/>External QS8 Anti-Spark
Input Protection + DC Link
3-Phase EPC2302 GaN Inverter
3x 0.5mΩ Inline Phase Shunts
Direct-Solder Motor Phase Pads
3x INA241A2 Current Amplifiers
VBUS / DC Current / Temp / Optional Phase Voltage
Gate Driver + Comparator Faults
Hardware Subsystems
Power Input and DC Link
6S LiPo input via soldered 8 AWG battery pigtail.
External QS8 anti-spark connector is assumed off-board.
PCB must include low-inductance DC link capacitance: local ceramics near each half-bridge plus bulk capacitance near the pigtail input.
Add TVS/clamp strategy and hot-plug/inrush considerations; GaN devices should not rely on avalanche robustness.
3-Phase GaN Power Stage
Six EPC2302 100 V GaN FETs.
Three LMG1210 half-bridge gate drivers.
Compact gate loops, Kelvin source routing, tight bootstrap/driver decoupling, and short DC-link loops are mandatory.
Direct solder motor phase pads for U/V/W outputs.
Control MCU Architecture
Use one STM32G474VET6.
Use advanced timer/HRTIM resources for 48 kHz center-aligned complementary PWM with deadtime and timer break protection.
ADC sampling must be synchronized to PWM center points and current-loop timing.
Feedback to STM32G474 ADCs
Three inline phase shunts: 0.5 mΩ each.
Three INA241A2 current amplifiers, one per phase.
Current-sense scaling target with 0.5 mΩ and 20 V/V gain:
60 A → 30 mV shunt voltage → 0.6 V output swing from reference.
With ~1.65 V reference offset: ±60 A maps approximately 1.05 V to 2.25 V.
100 A peak maps approximately 0.65 V to 2.65 V.
Shunt dissipation at 60 A RMS: 1.8 W per shunt.
DC bus voltage divider scaled for transients, not only 25.2 V.
Optional DC bus current sense, phase-voltage dividers, and NTC channels depending on ADC pin mapping.
Protection
LMG1210 UVLO/fault-related signals as available from datasheet-supported pins.
Fast analog overcurrent comparator path into STM32G474 timer break input should be included if practical.
Firmware protections: RMS current limit, thermal foldback, undervoltage cutoff, overvoltage response, stall/open-phase detection, DShot failsafe.
Interfaces and Connections
Table

VBAT / GND	Input	Soldered 8 AWG pigtail; external QS8 anti-spark connector
Motor phase outputs	Output	Direct solder U/V/W phase pads
DShot input	Input	DShot300 first, DShot600 target
SWD	Debug	Required for STM32G474 programming/debug
ADC feedback	Internal	3x phase current, VBUS, optional DC current, phase voltage, NTC
Fault/status	Internal / optional output	Gate-driver and protection status
Power and Runtime Expectations
Runtime is aircraft/battery dependent and not defined at ESC board level.
Control electronics expected rails:
Battery/VBUS: 6S LiPo, 25.2 V full charge.
Gate-driver rail(s): per LMG1210 datasheet requirements.
Logic/analog rail: 3.3 V for STM32G474 and ADC reference domain as required.
Regulator topology should use buck conversion from VBAT for auxiliary rails; avoid high-drop LDO from 6S except low-current post-regulation.
Power Tree and Power Budget
Table

Battery bus	6S / 25.2 V max	One 3-phase EPC2302 GaN power stage	60 A target; continuous/burst TBD
LMG1210 driver supply	TBD	3x half-bridge drivers	Datasheet-driven TBD
5 V / aux rail	TBD	Driver support / protection / optional peripherals	TBD
3.3 V logic	3.3 V	STM32G474VET6, analog references, pullups	TBD
Manufacturing and Assembly Expectations
PCB size: 70 mm × 55 mm.
PCB stackup: 6 layers.
High-current thermal layout for EPC2302 FETs, 0.5 mΩ shunts, DC link capacitors, and phase pads.
Soldered 8 AWG battery pigtail; external QS8 anti-spark connector.
Direct solder motor phase pads.
Include test points for VBUS, 3.3 V, driver rails, SWD, fault lines, ADC feedback nodes, and phase-current amplifier outputs.
Firmware-Relevant Hardware Requirements
48 kHz center-aligned PWM.
48 kHz FOC current loop.
DShot300 first; DShot600 target.
ADC injected conversions triggered at deterministic PWM points.
Watchdog and failsafe safe-state behavior.
Calibration support for ADC offsets, current-sense gains, VBUS divider ratio, and NTC curves.
Physical Design Expectations
Board outline: 70 mm × 55 mm.
6-layer stackup.
Battery pigtail and motor phase pads placed for short, wide, low-inductance current paths.
Input capacitor bank physically close to the GaN inverter.
Analog sense routing must avoid phase-switching nodes and use Kelvin connections to inline shunts.
Important Design Decisions
Scope is a single-channel validation ESC.
Use STM32G474VET6, not generic STM32G4.
Use EPC2302 100 V GaN FETs.
Use three TI LMG1210 half-bridge drivers.
Use three 0.5 mΩ inline phase shunts and INA241A2 current amplifiers.
Use 48 kHz center-aligned PWM and 48 kHz FOC current loop.
DShot300 first, DShot600 target.
PCB is 70 mm × 55 mm, 6-layer.