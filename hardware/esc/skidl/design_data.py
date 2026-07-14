"""Controlled Rev A component, BOM, and semiconductor pin metadata.

SKiDL will consume this module after the simulation release gate opens. Until
then it generates auditable BOM/pinout documentation without claiming that a
release schematic exists.
"""

from __future__ import annotations

CIRCUIT_REVISION = "ESC-REV-A-2026-07-12"
DATASHEET_REVISIONS = {
    "STM32G474VET6": "ST DS12288 Rev 8 / RM0440 Rev 9 (audit again at release)",
    "LMG1210RVRT": "TI SNOSD12D Rev D",
    "EPC2302": "EPC datasheet v1.1, 2026-04-29",
    "INA241A2IDGKR": "TI SBOSA30A Rev A",
    "TLV3202AIDGKR": "TI SBOS561C Rev C",
    "SN74LVC32APWR": "TI SCAS283U Rev U",
    "LMR51610YFDBVR": "TI SLUSEY1B Rev B",
    "TPS7A2033PDBVR": "TI SBVS338H Rev H",
    "OPA320AIDBVR": "TI SBOS513F Rev F",
    "SN74LVC1G17DBVR": "TI SCES351 datasheet current at 2026-07-12",
    "PESD3V3U1UL": "Nexperia PESD3V3U1UL datasheet current at 2026-07-12",
    "SM8S30A": "Littelfuse SM8S series datasheet current at 2026-07-12; revision not printed",
    "BAT46WJ,115": "Nexperia BAT46WJ product data sheet current at 2026-07-12",
    "BAT54S,215": "Nexperia BAT54 series product data sheet current at 2026-07-12",
    "LTST-C190KRKT": "Lite-On LTST-C190KRKT data sheet current at 2026-07-12",
}


def bom(refs, value, tolerance, rating, manufacturer, mpn, package, footprint,
        lifecycle, dnp, substitutions, purpose):
    return {
        "references": refs,
        "quantity": len([item for item in refs.split() if item]),
        "value": value,
        "tolerance": tolerance,
        "rating": rating,
        "manufacturer": manufacturer,
        "mpn": mpn,
        "package": package,
        "kicad_footprint": footprint,
        "lifecycle_source_notes": lifecycle,
        "dnp": dnp,
        "approved_substitutions": substitutions,
        "purpose": purpose,
    }


BOM = [
    bom("J101", "8 AWG battery landing pair", "fabrication drawing", "100 A bench pulse class", "PCB fabricated feature", "ESC_PAD_BATTERY_8AWG_REV_A", "custom copper pads", "ESC:Battery_Pigtail_8AWG", "Project-local controlled footprint; no catalog connector", "NO", "None without mechanical review", "VBAT/PGND pigtail lands and strain relief"),
    bom("J201 J202 J203", "motor phase solder pad", "fabrication drawing", "100 A bench pulse class", "PCB fabricated feature", "ESC_PAD_MOTOR_10AWG_REV_A", "custom copper pad", "ESC:Motor_Phase_Pad_10AWG", "Project-local controlled footprint", "NO", "None without mechanical review", "U/V/W motor lead lands"),
    bom("J601", "Tag-Connect 6-pin no-legs", "n/a", "3.3 V", "Tag-Connect", "TC2030-IDC-NL", "6-pin cable footprint", "Tag-Connect:TC2030-IDC-NL", "Active; cable is test equipment, footprint on PCB", "NO", "TC2030-IDC with legged footprint only after mechanical review", "SWD/NRST/power debug"),
    bom("J602", "1x4 2.54 mm header", "n/a", "3.3 V", "Samtec", "TSW-104-07-G-S", "THT 1x4", "Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical", "Active; may be omitted after bring-up", "NO", "Harwin M20-9990445", "DShot/GND/UART debug"),
    bom("H1 H2 H3 H4", "M3 mounting hole", "3.2 mm drill", "NPTH", "PCB fabricated feature", "ESC_M3_NPTH_REV_A", "NPTH", "MountingHole:MountingHole_3.2mm_M3", "Fabricated feature", "NO", "None", "Mounting/tooling holes"),
    bom("NT1", "AGND-to-PGND net tie", "fabrication drawing", "single-point connection", "PCB fabricated feature", "ESC_NET_TIE_AGND_PGND_REV_A", "two-pad copper short", "NetTie:NetTie-2_SMD_Pad0.5mm", "Project-local controlled connection", "NO", "None; location is part of the analog-return design", "Join AGND to PGND beside MCU analog decoupling return"),
    bom("W101", "8 AWG red silicone wire", "n/a", "200 C, 600 V", "Alpha Wire", "6718 RD005", "stranded wire", "ESC:Wire_8AWG_Pigtail", "Active; cut length set by assembly drawing", "NO", "Alpha Wire 6718 RD001", "VBAT pigtail"),
    bom("W102", "8 AWG black silicone wire", "n/a", "200 C, 600 V", "Alpha Wire", "6718 BK005", "stranded wire", "ESC:Wire_8AWG_Pigtail", "Active; cut length set by assembly drawing", "NO", "Alpha Wire 6718 BK001", "PGND pigtail"),
    bom("D101", "SM8S30A", "unidirectional", "30 V standoff, 6600 W pulse", "Littelfuse", "SM8S30A", "DO-218AB", "ESC:DO-218AB_SM8S", "Active; source from authorized distributor", "NO", "Vishay SM8S30AHE3_A/I after surge review", "VBAT transient clamp"),
    bom("C101 C102", "470 uF", "+/-20%", "50 V, low ESR", "Panasonic", "EEU-FR1H471", "radial 10x20 mm", "Capacitor_THT:CP_Radial_D10.0mm_P5.00mm", "Active; FR series", "NO", "Rubycon 50ZLH470MEFC10X20 after ripple/height review", "DC-link bulk"),
    bom("R101", "10 kOhm", "+/-5%", "0.5 W, 200 V", "Panasonic", "ERJ-1TYJ103U", "2512", "Resistor_SMD:R_2512_6332Metric", "Active", "NO", "Vishay CRCW251210K0JNEG", "DC-link discharge"),
    bom("C201 C202 C203 C204 C205 C206 C511 C512", "4.7 uF", "+/-10%", "100 V X7S", "TDK", "C3225X7S2A475K200AB", "1210", "Capacitor_SMD:C_1210_3225Metric", "Active; account for DC-bias derating", "NO", "Murata GRM32EC72A475KE05 after bias/ripple review", "Local DC link and buck input"),
    bom("C207 C208 C209 C513", "0.1 uF", "+/-10%", "100 V X7R", "TDK", "C3216X7R2A104K160AA", "1206", "Capacitor_SMD:C_1206_3216Metric", "Active", "NO", "Murata GRM31C7U2A104JA01", "High-frequency bus/buck input decoupling"),
    bom("Q201 Q202 Q203 Q204 Q205 Q206", "100 V eGaN FET", "1.8 mOhm max", "100 V continuous, 6/-4 V VGS abs max", "EPC", "EPC2302", "3x5 mm PQFN, 7 terminals", "ESC:EPC_D0606F_100V_EPC2302", "Active; EPC Q4 2024 cross-reference maps EPC2302 to D0606F; copy of hashed vendor footprint required after gate", "NO", "None; any FET change forces new switching/layout validation", "Three inverter half bridges"),
    bom("U201 U202 U203", "200 V GaN half-bridge driver", "n/a", "4.75-5.25 V bypass supply", "Texas Instruments", "LMG1210RVRT", "RVR WQFN-19 + two thermal pads", "ESC:TI_RVR_WQFN19_LMG1210", "Active; small-reel orderable", "NO", "LMG1210RVRR only packaging substitution", "U/V/W gate drivers"),
    bom("D201 D202 D203", "BAT46WJ", "n/a", "100 V Schottky", "Nexperia", "BAT46WJ,115", "SOD323F", "Diode_SMD:D_SOD-323F", "Active", "NO", "Diodes Inc. SD101CWS-7-F after capacitance review", "Bootstrap diodes"),
    bom("C210 C211 C212", "0.47 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C474K080AC", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188C71C474KA88", "Bootstrap capacitors"),
    bom("R201 R202 R203", "2.2 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-072R2L", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW06032R20FKEA", "Bootstrap surge limiting"),
    bom("R204 R205 R206 R207 R208 R209", "88.7 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0788K7L", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-8872-B-T5", "LMG1210 DHL/DLH nominal 7.9 ns"),
    bom("R210 R211 R212 R213 R214 R215", "1.0 Ohm", "+/-1%", "0.1 W pulse", "Yageo", "RC0402FR-071RL", "0402", "Resistor_SMD:R_0402_1005Metric", "Active", "NO", "Vishay CRCW04021R00FKED", "GaN gate resistors"),
    bom("R216 R217 R218 R219 R220 R221", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060310K0FKEA", "Gate-source pulldowns"),
    bom("R222 R223 R224", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060310K0FKEA", "Driver-enable pulldowns"),
    bom("R225 R226 R227", "33 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0733RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060333R0FKEA", "PWM input damping"),
    bom("R228 R229 R230", "100 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100KFKEA", "PWM local pulldowns"),
    bom("C213 C214 C215", "4.7 uF", "+/-10%", "16 V X7R", "TDK", "C2012X7R1C475K125AC", "0805", "Capacitor_SMD:C_0805_2012Metric", "Active", "NO", "Murata GRM21BC71C475KE11", "Driver VDD bulk bypass"),
    bom("C216 C217 C218", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "Driver VDD HF bypass"),
    bom("R231 R232 R233 R234 R235 R236", "10 Ohm", "+/-1%", "0.25 W", "Yageo", "RC1206FR-0710RL", "1206", "Resistor_SMD:R_1206_3216Metric", "Active", "YES", "Vishay CRCW120610R0FKEA", "DNP snubber series resistor"),
    bom("C219 C220 C221 C222 C223 C224", "330 pF", "+/-5%", "100 V C0G", "TDK", "C1608C0G2A331J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "YES", "Murata GRM1885C2A331JA01", "DNP snubber capacitor"),
    bom("R301 R302 R303", "0.5 mOhm", "+/-1%", "9 W at 70 C, derate by terminal temp", "Vishay Dale", "WSLP3921L5000FEA", "3921 metal strip", "ESC:WSLP3921_Kelvin_4Pad", "Active; AEC-Q200 family", "NO", "WSLP4026L5000FEA after footprint/thermal review", "U/V/W phase shunts"),
    bom("U301 U302 U303", "20 V/V current-sense amplifier", "A2 grade", "-5 to 110 V common mode", "Texas Instruments", "INA241A2IDGKR", "VSSOP-8 DGK", "Package_MSOP:VSSOP-8_3.0x3.0mm_P0.65mm", "Active", "NO", "INA241A2IDGKT only packaging substitution", "Phase current amplifiers"),
    bom("R304 R305 R306 R307 R308 R309", "10 Ohm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0710RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-100-B-T5", "INA Kelvin input isolation"),
    bom("C301 C302 C303", "1 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H102JA01", "INA differential input filter"),
    bom("R310 R311 R312", "33 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0733RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060333R0FKEA", "ADC isolation"),
    bom("C304 C305 C306", "1 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H102JA01", "ADC settling filter"),
    bom("C307 C308 C309", "1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C105K080AC", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188C71C105KA12", "INA local supply bulk"),
    bom("C310 C311 C312", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "INA local supply HF bypass"),
    bom("U401 U402 U403", "dual 40 ns comparator", "A grade", "1.8-5.5 V, push-pull", "Texas Instruments", "TLV3202AIDGKR", "VSSOP-8 DGK", "Package_MSOP:VSSOP-8_3.0x3.0mm_P0.65mm", "Active in TI ordering data checked 2026-07-12", "NO", "TLV3202AIDGKT only packaging substitution", "Per-phase current window comparator"),
    bom("U404 U405", "quad 2-input OR", "LVC", "1.65-3.6 V", "Texas Instruments", "SN74LVC32APWR", "TSSOP-14 PW", "Package_SO:TSSOP-14_4.4x5mm_P0.65mm", "Active", "NO", "SN74LVC32APW only tray packaging", "Six-input overcurrent OR tree"),
    bom("R401 R402", "10.0 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-103-B-T5", "OC threshold dividers"),
    bom("R403 R404", "34.0 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0734KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-343-B-T5", "OC threshold dividers"),
    bom("C401 C402", "10 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H103J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H103JA01", "Threshold filtering"),
    bom("R405 R406 R407 R408 R409 R410 R411 R412 R413 R414 R415 R416", "100 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100RFKEA", "Comparator signal/reference input filters"),
    bom("C403 C404 C405 C406 C407 C408 C409 C410 C411 C412 C413 C414", "220 pF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H221J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H221JA01", "Comparator input filters"),
    bom("R417 R418 R419 R420 R421 R422", "33.2 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0733K2L", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060333K2FKEA", "Comparator positive hysteresis"),
    bom("C415 C416 C417 C418 C419", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "Comparator/logic decoupling"),
    bom("R423", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060310K0FKEA", "OC_FAULT pulldown"),
    bom("R424", "100 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100RFKEA", "HRTIM fault input isolation"),
    bom("R425", "1 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-071KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW06031K00FKEA", "FAULT_INJECT isolation"),
    bom("R426", "100 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100KFKEA", "FAULT_INJECT pulldown"),
    bom("U501", "1 A 65 V synchronous buck", "1.1 MHz forced PWM", "4-65 V input", "Texas Instruments", "LMR51610YFDBVR", "SOT-23-6 DBV", "Package_TO_SOT_SMD:SOT-23-6", "Active; QSPICE model is PSpice-encrypted", "NO", "LMR51610YFDBVT packaging only", "VBAT to 5V_DRV"),
    bom("L501", "22 uH", "+/-20%", "1.7 A Isat class", "Bourns", "SRN6045-220M", "6x6 mm shielded", "Inductor_SMD:L_Bourns_SRN6045", "Active", "NO", "Coilcraft XAL6060-223ME after ripple/loss review", "Buck inductor"),
    bom("C501", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "Buck CB-SW capacitor"),
    bom("C502 C503", "10 uF", "+/-10%", "16 V X7R", "TDK", "C3216X7R1C106K160AC", "1206", "Capacitor_SMD:C_1206_3216Metric", "Active; bias derating included in design", "NO", "Murata GRM31CR71C106KA12", "5V_DRV output"),
    bom("C518", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "5V_DRV buck-output high-frequency bypass"),
    bom("R501", "52.3 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Susumu", "RG1608P-5232-B-T5", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Yageo RT0603BRD0752K3L", "Buck upper feedback"),
    bom("R502", "10.0 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-103-B-T5", "Buck lower feedback"),
    bom("R503", "100 kOhm", "+/-1%", "0.25 W, 200 V", "Yageo", "RC1206FR-07100KL", "1206", "Resistor_SMD:R_1206_3216Metric", "Active", "NO", "Vishay CRCW1206100KFKEA", "Buck enable-delay resistor"),
    bom("C504", "10 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H103J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H103JA01", "Buck enable-delay capacitor"),
    bom("U502", "3.3 V 300 mA low-noise LDO", "fixed 3.3 V", "6 V max input", "Texas Instruments", "TPS7A2033PDBVR", "SOT-23-5 DBV", "Package_TO_SOT_SMD:SOT-23-5", "Active", "NO", "TPS7A2033PDBVT packaging only", "5V_DRV to 3V3_LOGIC"),
    bom("C505 C506", "10 uF", "+/-10%", "16 V X7R", "TDK", "C3216X7R1C106K160AC", "1206", "Capacitor_SMD:C_1206_3216Metric", "Active", "NO", "Murata GRM31CR71C106KA12", "LDO input/output"),
    bom("C507 C508", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "LDO HF bypass"),
    bom("FB501", "120 Ohm at 100 MHz", "+/-25%", "3 A", "Murata", "BLM18KG121TN1D", "0603 ferrite", "Inductor_SMD:L_0603_1608Metric", "Active", "NO", "TDK MPZ1608S121ATA00", "3V3_ANALOG isolation"),
    bom("C509", "10 uF", "+/-10%", "16 V X7R", "TDK", "C3216X7R1C106K160AC", "1206", "Capacitor_SMD:C_1206_3216Metric", "Active", "NO", "Murata GRM31CR71C106KA12", "Analog-island bulk filtering"),
    bom("C510", "1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C105K080AC", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188C71C105KA12", "Analog-island local filtering"),
    bom("C514", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "Analog-island high-frequency filtering"),
    bom("U503", "20 MHz RRIO op amp", "unity gain stable", "1.8-5.5 V", "Texas Instruments", "OPA320AIDBVR", "SOT-23-5 DBV", "Package_TO_SOT_SMD:SOT-23-5", "Active", "NO", "OPA320AIDBVT packaging only", "1.65 V reference buffer"),
    bom("R504 R505", "10.0 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-103-B-T5", "Ratiometric midpoint"),
    bom("R506", "10 Ohm", "+/-0.1%", "0.1 W", "Yageo", "RT0603BRD0710RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-100-B-T5", "Reference output isolation"),
    bom("C515", "1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C105K080AC", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188C71C105KA12", "Reference output filtering"),
    bom("C516 C517", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "Reference/op-amp high-frequency bypass"),
    bom("U601", "STM32G4 MCU", "170 MHz", "3.3 V, -40 to 85 C T6", "STMicroelectronics", "STM32G474VET6", "LQFP-100", "Package_QFP:LQFP-100_14x14mm_P0.5mm", "Active", "NO", "STM32G474VET6TR packaging only", "FOC, PWM, ADC, DShot, fault control"),
    bom("Y601", "8 MHz crystal", "+/-10 ppm", "8 pF load", "NDK", "NX3225GD-8MHZ-STD-CRA-3", "3225 4-pad", "Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm", "Active", "NO", "Abracon ABM8-8.000MHZ-B2-T after load calculation", "MCU HSE"),
    bom("C601 C602", "12 pF", "+/-2%", "50 V C0G", "TDK", "C1608C0G1H120G080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active; tune from measured board capacitance if needed", "NO", "Murata GRM1885C1H120GA01", "Crystal load"),
    bom("R601", "1 MOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-071ML", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "YES", "Vishay CRCW06031M00FKEA", "DNP crystal feedback"),
    bom("R602", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060310K0FKEA", "NRST pullup"),
    bom("R603", "100 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100KFKEA", "BOOT0 pulldown"),
    bom("C603", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "NRST filter"),
    bom("C604 C605 C606 C607 C608 C609 C610 C611", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1005X7R1C104K050BB", "0402", "Capacitor_SMD:C_0402_1005Metric", "Active", "NO", "Murata GRM155R71C104KA88", "MCU VDD/VDDA/VREF/VBAT decoupling"),
    bom("C614", "4.7 uF", "+/-10%", "16 V X7R", "TDK", "C2012X7R1C475K125AC", "0805", "Capacitor_SMD:C_0805_2012Metric", "Active", "NO", "Murata GRM21BC71C475KE11", "MCU logic bulk"),
    bom("C615 C616", "1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C105K080AC", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188C71C105KA12", "MCU analog/reference bulk"),
    bom("U602", "single Schmitt buffer", "LVC", "5.5 V tolerant input", "Texas Instruments", "SN74LVC1G17DBVR", "SOT-23-5 DBV", "Package_TO_SOT_SMD:SOT-23-5", "Active", "NO", "SN74LVC1G17DCKR after footprint change", "DShot input conditioning"),
    bom("D601", "3.3 V low-capacitance ESD", "n/a", "IEC 61000-4-2 protection class", "Nexperia", "PESD3V3U1UL", "DFN1006-2 SOD882", "Diode_SMD:D_SOD-882", "Active", "NO", "PESD3V3S1UL after capacitance/footprint review", "DShot ESD clamp"),
    bom("R604", "100 Ohm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100RL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100RFKEA", "DShot series isolation"),
    bom("R605", "100 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-07100KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW0603100KFKEA", "DShot input pulldown"),
    bom("C617", "0.1 uF", "+/-10%", "16 V X7R", "TDK", "C1608X7R1C104K080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM188R71C104KA01", "DShot buffer bypass"),
    bom("R606", "1 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-071KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW06031K00FKEA", "Status LED current limit"),
    bom("D602", "red status LED", "20 mcd class", "2.0 V nominal, 20 mA max", "Lite-On", "LTST-C190KRKT", "0603", "LED_SMD:LED_0603_1608Metric", "Active", "NO", "Kingbright APT1608LSECK/J3-PRV after optical review", "MCU active-low status indication"),
    bom("R607 R608", "100 kOhm", "+/-0.1%", "0.1 W, 25 ppm/C", "Yageo", "RT0603BRD07100KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-104-B-T5", "5V_DRV monitor divider"),
    bom("R609 R610 R611", "1 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-071KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW06031K00FKEA", "Rail/reference ADC isolation"),
    bom("C618 C619 C620", "1 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H102JA01", "Rail/reference ADC filters"),
    bom("R701 R702 R703", "130 kOhm", "+/-0.1%", "0.25 W, 200 V", "Yageo", "RT1206BRD07130KL", "1206", "Resistor_SMD:R_1206_3216Metric", "Active", "NO", "Susumu RG3216P-134-B-T5", "VBUS divider high leg"),
    bom("R704", "33.2 kOhm", "+/-0.1%", "0.1 W", "Yageo", "RT0603BRD0733K2L", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-3322-B-T5", "VBUS divider low leg"),
    bom("R705", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW060310K0FKEA", "VBUS ADC isolation"),
    bom("C701", "1 nF", "+/-5%", "100 V C0G", "TDK", "C1608C0G2A102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C2A102JA01", "VBUS divider filter"),
    bom("D701", "dual Schottky clamp", "n/a", "30 V, 200 mA", "Nexperia", "BAT54S,215", "SOT-23", "Package_TO_SOT_SMD:SOT-23", "Active", "NO", "Diodes Inc. BAT54S-7-F", "VBUS ADC rail clamp"),
    bom("TH701 TH702 TH703", "10 kOhm NTC", "+/-1%, B3380 +/-0.5%", "-55 to 150 C", "Murata", "NCU18XH103FBSRB", "0603", "Thermistor:Thermistor_0603_1608Metric", "Active new NCU family", "NO", "NCP18XH103F03RB only for prototypes below 125 C and with NRND acceptance", "U/V/W power-stage temperature"),
    bom("R706 R707 R708", "10.0 kOhm", "+/-0.1%", "0.1 W", "Yageo", "RT0603BRD0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Susumu RG1608P-103-B-T5", "NTC pullups"),
    bom("R709 R710 R711", "1 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-071KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Active", "NO", "Vishay CRCW06031K00FKEA", "NTC ADC isolation"),
    bom("C702 C703 C704", "1 nF", "+/-5%", "50 V C0G", "TDK", "C1608C0G1H102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Active", "NO", "Murata GRM1885C1H102JA01", "NTC ADC filters"),
    bom("R720 R721 R722 R723 R724 R725 R726 R727 R728", "130 kOhm", "+/-0.1%", "0.25 W, 200 V", "Yageo", "RT1206BRD07130KL", "1206", "Resistor_SMD:R_1206_3216Metric", "Optional observer feature; three series resistors per phase", "YES", "Susumu RG3216P-134-B-T5", "DNP U/V/W phase-voltage divider high legs"),
    bom("R729 R730 R731", "33.2 kOhm", "+/-0.1%", "0.1 W", "Yageo", "RT0603BRD0733K2L", "0603", "Resistor_SMD:R_0603_1608Metric", "Optional observer feature", "YES", "Susumu RG1608P-3322-B-T5", "DNP U/V/W phase-voltage divider low legs"),
    bom("R732 R733 R734", "10 kOhm", "+/-1%", "0.1 W", "Yageo", "RC0603FR-0710KL", "0603", "Resistor_SMD:R_0603_1608Metric", "Optional observer feature", "YES", "Vishay CRCW060310K0FKEA", "DNP U/V/W phase-voltage ADC isolation"),
    bom("D720 D721 D722", "dual Schottky clamp", "n/a", "30 V, 200 mA", "Nexperia", "BAT54S,215", "SOT-23", "Package_TO_SOT_SMD:SOT-23", "Optional observer feature", "YES", "Diodes Inc. BAT54S-7-F", "DNP U/V/W phase-voltage ADC clamps"),
    bom("C720 C721 C722", "1 nF", "+/-5%", "100 V C0G", "TDK", "C1608C0G2A102J080AA", "0603", "Capacitor_SMD:C_0603_1608Metric", "Optional observer feature", "YES", "Murata GRM1885C2A102JA01", "DNP U/V/W phase-voltage filters"),
    bom("TP101 TP102 TP201 TP202 TP203 TP204 TP205 TP206 TP211 TP212 TP213 TP214 TP215 TP216 TP221 TP222 TP223 TP224 TP225 TP226 TP301 TP302 TP303 TP401 TP501 TP502 TP503 TP504 TP505 TP601 TP602 TP603 TP604", "1.0 mm SMT probe pad", "fabrication drawing", "measurement only; no current injection", "PCB fabricated feature", "ESC_PROBE_PAD_1MM_REV_A", "bare copper test pad", "TestPoint:TestPoint_Pad_D1.0mm", "Project-local probe-access convention", "NO", "None without probe/clearance review", "Differential/spring-probe access; never attach grounded probes to switching nodes"),
]


PIN_DEFS = {
    "LMG1210RVRT": [(1,"NC","NC"),(2,"VIN","power_in"),(3,"VSS","power_in"),(4,"VDD","power_in"),(5,"DHL","input"),(6,"DLH","input"),(7,"VSS","power_in"),(8,"LO","output"),(9,"HS","power_in"),(10,"HO","output"),(11,"NC","NC"),(12,"HB","power_in"),(13,"HS","power_in"),(14,"NC1","passive"),(15,"NC","NC"),(16,"HS","power_in"),(17,"BST","passive"),(18,"EN_HI","input"),(19,"PWM_LI","input"),(20,"VSS_THERMAL_PAD","power_in"),(21,"HS_THERMAL_PAD","power_in")],
    "EPC2302": [(1,"GATE","input"),(2,"SOURCE","power_in"),(3,"DRAIN","power_in"),(4,"SOURCE","power_in"),(5,"DRAIN","power_in"),(6,"SOURCE","power_in"),(7,"DRAIN","power_in")],
    "INA241A2IDGKR": [(1,"IN-","input"),(2,"GND","power_in"),(3,"REF2","input"),(4,"NC","passive"),(5,"OUT","output"),(6,"VS","power_in"),(7,"REF1","input"),(8,"IN+","input")],
    "TLV3202AIDGKR": [(1,"1OUT","output"),(2,"1IN-","input"),(3,"1IN+","input"),(4,"GND","power_in"),(5,"2IN+","input"),(6,"2IN-","input"),(7,"2OUT","output"),(8,"VCC","power_in")],
    "SN74LVC32APWR": [(1,"1A","input"),(2,"1B","input"),(3,"1Y","output"),(4,"2A","input"),(5,"2B","input"),(6,"2Y","output"),(7,"GND","power_in"),(8,"3Y","output"),(9,"3A","input"),(10,"3B","input"),(11,"4Y","output"),(12,"4A","input"),(13,"4B","input"),(14,"VCC","power_in")],
    "LMR51610YFDBVR": [(1,"CB","passive"),(2,"GND","power_in"),(3,"FB","input"),(4,"EN","input"),(5,"VIN","power_in"),(6,"SW","power_out")],
    "TPS7A2033PDBVR": [(1,"IN","power_in"),(2,"GND","power_in"),(3,"EN","input"),(4,"NC","NC"),(5,"OUT","power_out")],
    "OPA320AIDBVR": [(1,"OUT","output"),(2,"V-","power_in"),(3,"IN+","input"),(4,"IN-","input"),(5,"V+","power_in")],
    "SN74LVC1G17DBVR": [(1,"NC","NC"),(2,"A","input"),(3,"GND","power_in"),(4,"Y","output"),(5,"VCC","power_in")],
    "PESD3V3U1UL": [(1,"K","passive"),(2,"A","passive")],
    "SM8S30A": [(1,"A","passive"),(2,"K","passive")],
    "BAT54S,215": [(1,"A1","passive"),(2,"K2","passive"),(3,"K1_A2","passive")],
    "BAT46WJ,115": [(1,"K","passive"),(2,"A","passive")],
    "LTST-C190KRKT": [(1,"K","passive"),(2,"A","passive")],
}


MCU_NAMES = {
1:"PE2",2:"PE3",3:"PE4",4:"PE5",5:"PE6",6:"VBAT",7:"PC13",8:"PC14",9:"PC15",10:"PF9",11:"PF10",12:"PF0",13:"PF1",14:"PG10_NRST",15:"PC0",16:"PC1",17:"PC2",18:"PC3",19:"PF2",20:"PA0",21:"PA1",22:"PA2",23:"VSS",24:"VDD",25:"PA3",26:"PA4",27:"PA5",28:"PA6",29:"PA7",30:"PC4",31:"PC5",32:"PB0",33:"PB1",34:"PB2",35:"VSSA",36:"VREF+",37:"VDDA",38:"PE7",39:"PE8",40:"PE9",41:"PE10",42:"PE11",43:"PE12",44:"PE13",45:"PE14",46:"PE15",47:"PB10",48:"VSS",49:"VDD",50:"PB11",51:"PB12",52:"PB13",53:"PB14",54:"PB15",55:"PD8",56:"PD9",57:"PD10",58:"PD11",59:"PD12",60:"PD13",61:"PD14",62:"PD15",63:"VSS",64:"VDD",65:"PC6",66:"PC7",67:"PC8",68:"PC9",69:"PA8",70:"PA9",71:"PA10",72:"PA11",73:"PA12",74:"VSS",75:"VDD",76:"PA13",77:"PA14",78:"PA15",79:"PC10",80:"PC11",81:"PC12",82:"PD0",83:"PD1",84:"PD2",85:"PD3",86:"PD4",87:"PD5",88:"PD6",89:"PD7",90:"PB3",91:"PB4",92:"PB5",93:"PB6",94:"PB7",95:"PB8",96:"PB9",97:"PE0",98:"PE1",99:"VSS",100:"VDD"}

MCU_NETS = {pin: f"NC_SPARE_{pin:03d}" for pin in MCU_NAMES}
MCU_NETS.update({1:"DRV_EN_U",2:"DRV_EN_V",3:"DRV_EN_W",4:"FAULT_INJECT",5:"STATUS_LED",6:"3V3_LOGIC",12:"HSE_IN",13:"HSE_OUT",14:"NRST",15:"TEMP_U",16:"TEMP_V",17:"TEMP_W",18:"5V_MON",20:"ISENSE_U",21:"ISENSE_V",22:"ISENSE_W",23:"DGND",24:"3V3_LOGIC",25:"VBUS_SENSE",30:"3V3_MON",31:"IREF_MON",32:"PHASE_VOLT_U_DNP",33:"PHASE_VOLT_V_DNP",34:"PHASE_VOLT_W_DNP",35:"AGND",36:"3V3_ANALOG",37:"3V3_ANALOG",48:"DGND",49:"3V3_LOGIC",51:"PWM_U",53:"PWM_V",59:"DSHOT_CAPTURE",63:"DGND",64:"3V3_LOGIC",66:"OC_FAULT",67:"PWM_W",74:"DGND",75:"3V3_LOGIC",76:"SWDIO",77:"SWCLK",87:"UART_TX",88:"UART_RX",90:"SWO",95:"BOOT0",99:"DGND",100:"3V3_LOGIC"})
PIN_DEFS["STM32G474VET6"] = [(pin, MCU_NAMES[pin], "power_in" if MCU_NAMES[pin] in {"VDD","VSS","VDDA","VSSA","VREF+","VBAT"} else "bidirectional") for pin in range(1,101)]


def phase_semiconductors():
    instances = []
    for idx, phase in enumerate("UVW"):
        driver_ref = f"U{201+idx}"
        high_ref = f"Q{201+2*idx}"
        low_ref = f"Q{202+2*idx}"
        ina_ref = f"U{301+idx}"
        comp_ref = f"U{401+idx}"
        instances += [
            (driver_ref,"LMG1210RVRT",{1:"NC",2:"5V_DRV",3:"PGND",4:"5V_DRV",5:f"DT_DHL_{phase}",6:f"DT_DLH_{phase}",7:"PGND",8:f"GATE_LO_{phase}",9:f"PH_{phase}",10:f"GATE_HO_{phase}",11:"NC",12:f"HB_{phase}",13:f"PH_{phase}",14:f"PH_{phase}",15:"NC",16:f"PH_{phase}",17:f"BST_{phase}",18:f"DRV_EN_{phase}",19:f"PWM_{phase}_FILT",20:"PGND",21:f"PH_{phase}"}),
            (high_ref,"EPC2302",{1:f"GATE_HO_{phase}",2:f"PH_{phase}",3:"VBAT",4:f"PH_{phase}",5:"VBAT",6:f"PH_{phase}",7:"VBAT"}),
            (low_ref,"EPC2302",{1:f"GATE_LO_{phase}",2:f"SHUNT_{phase}_P",3:f"PH_{phase}",4:f"SHUNT_{phase}_P",5:f"PH_{phase}",6:f"SHUNT_{phase}_P",7:f"PH_{phase}"}),
            (ina_ref,"INA241A2IDGKR",{1:f"INA_{phase}_INN",2:"AGND",3:"IREF_1V65",4:"AGND",5:f"ISENSE_{phase}_RAW",6:"3V3_ANALOG",7:"IREF_1V65",8:f"INA_{phase}_INP"}),
            (comp_ref,"TLV3202AIDGKR",{1:f"OC_HI_{phase}",2:f"OC_HI_REF_LOCAL_{phase}",3:f"ISENSE_HI_LOCAL_{phase}",4:"AGND",5:f"OC_LO_REF_LOCAL_{phase}",6:f"ISENSE_LO_LOCAL_{phase}",7:f"OC_LO_{phase}",8:"3V3_ANALOG"}),
        ]
    return instances


SEMICONDUCTOR_INSTANCES = phase_semiconductors() + [
    ("D101","SM8S30A",{1:"PGND",2:"VBAT"}),
    ("D201","BAT46WJ,115",{1:"HB_U",2:"BST_U"}),
    ("D202","BAT46WJ,115",{1:"HB_V",2:"BST_V"}),
    ("D203","BAT46WJ,115",{1:"HB_W",2:"BST_W"}),
    ("U404","SN74LVC32APWR",{1:"OC_HI_U",2:"OC_LO_U",3:"OC_U",4:"OC_HI_V",5:"OC_LO_V",6:"OC_V",7:"DGND",8:"OC_W",9:"OC_HI_W",10:"OC_LO_W",11:"OC_UV",12:"OC_U",13:"OC_V",14:"3V3_LOGIC"}),
    ("U405","SN74LVC32APWR",{1:"OC_UV",2:"OC_W",3:"OC_ALL",4:"OC_ALL",5:"FAULT_INJECT_FILT",6:"OC_FAULT_PRE",7:"DGND",8:"NC",9:"DGND",10:"DGND",11:"NC",12:"DGND",13:"DGND",14:"3V3_LOGIC"}),
    ("U501","LMR51610YFDBVR",{1:"BUCK_CB",2:"PGND",3:"BUCK_FB",4:"BUCK_EN",5:"VBAT",6:"BUCK_SW"}),
    ("U502","TPS7A2033PDBVR",{1:"5V_DRV",2:"DGND",3:"5V_DRV",4:"NC",5:"3V3_LOGIC"}),
    ("U503","OPA320AIDBVR",{1:"IREF_PRE",2:"AGND",3:"IREF_DIV",4:"IREF_PRE",5:"3V3_ANALOG"}),
    ("U602","SN74LVC1G17DBVR",{1:"NC",2:"DSHOT_PROTECTED",3:"DGND",4:"DSHOT_CAPTURE",5:"3V3_LOGIC"}),
    ("D601","PESD3V3U1UL",{1:"DSHOT_PROTECTED",2:"DGND"}),
    ("D602","LTST-C190KRKT",{1:"STATUS_LED",2:"STATUS_LED_ANODE"}),
    ("D701","BAT54S,215",{1:"AGND",2:"3V3_ANALOG",3:"VBUS_SENSE"}),
    ("D720","BAT54S,215",{1:"AGND",2:"3V3_ANALOG",3:"PHASE_VOLT_U_DNP"}),
    ("D721","BAT54S,215",{1:"AGND",2:"3V3_ANALOG",3:"PHASE_VOLT_V_DNP"}),
    ("D722","BAT54S,215",{1:"AGND",2:"3V3_ANALOG",3:"PHASE_VOLT_W_DNP"}),
    ("U601","STM32G474VET6",MCU_NETS),
]


PIN_NOTES = {
    "LMG1210RVRT": "NC pins open; NC1 tied to HS; VSS/HS thermal pads must use separate copper islands; VIN tied to VDD in 5 V bypass mode.",
    "EPC2302": "Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.",
    "INA241A2IDGKR": "Pin 4 NC is tied to AGND per TI recommendation; REF1/REF2 share the buffered midpoint.",
    "TLV3202AIDGKR": "Push-pull outputs go only to OR-gate inputs; never wire-OR.",
    "STM32G474VET6": "Every unused GPIO has a unique NC_SPARE documentation net and is configured analog/no-pull in firmware.",
}
