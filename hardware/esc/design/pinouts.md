# Rev A semiconductor pin audit

Circuit revision: `ESC-REV-A-2026-07-12`. This file is generated from `skidl/design_data.py`; edit the source, not this export.

## U201 — LMG1210RVRT

NC pins open; NC1 tied to HS; VSS/HS thermal pads must use separate copper islands; VIN tied to VDD in 5 V bypass mode.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 2 | `VIN` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 3 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 4 | `VDD` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 5 | `DHL` | input | `DT_DHL_U` | 88.7 kOhm 0.1% to VSS | Not unused |
| 6 | `DLH` | input | `DT_DLH_U` | 88.7 kOhm 0.1% to VSS | Not unused |
| 7 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 8 | `LO` | output | `GATE_LO_U` | Per circuit definition | Not unused |
| 9 | `HS` | power_in | `PH_U` | Per circuit definition | Not unused |
| 10 | `HO` | output | `GATE_HO_U` | Per circuit definition | Not unused |
| 11 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 12 | `HB` | power_in | `HB_U` | Per circuit definition | Not unused |
| 13 | `HS` | power_in | `PH_U` | Per circuit definition | Not unused |
| 14 | `NC1` | passive | `PH_U` | Per circuit definition | Not unused |
| 15 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 16 | `HS` | power_in | `PH_U` | Per circuit definition | Not unused |
| 17 | `BST` | passive | `BST_U` | Per circuit definition | Not unused |
| 18 | `EN_HI` | input | `DRV_EN_U` | 10 kOhm pulldown; disabled by default | Not unused |
| 19 | `PWM_LI` | input | `PWM_U_FILT` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 20 | `VSS_THERMAL_PAD` | power_in | `PGND` | Per circuit definition | Not unused |
| 21 | `HS_THERMAL_PAD` | power_in | `PH_U` | Per circuit definition | Not unused |

## Q201 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_HO_U` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `PH_U` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `PH_U` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `PH_U` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |

## Q202 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_LO_U` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `SHUNT_U_P` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `PH_U` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `SHUNT_U_P` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `PH_U` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `SHUNT_U_P` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `PH_U` | Per circuit definition | Not unused |

## U301 — INA241A2IDGKR

Pin 4 NC is tied to AGND per TI recommendation; REF1/REF2 share the buffered midpoint.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `IN-` | input | `INA_U_INN` | Per circuit definition | Not unused |
| 2 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 3 | `REF2` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 4 | `NC` | passive | `AGND` | Per circuit definition | Not unused |
| 5 | `OUT` | output | `ISENSE_U_RAW` | Per circuit definition | Not unused |
| 6 | `VS` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 7 | `REF1` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 8 | `IN+` | input | `INA_U_INP` | Per circuit definition | Not unused |

## U401 — TLV3202AIDGKR

Push-pull outputs go only to OR-gate inputs; never wire-OR.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `1OUT` | output | `OC_HI_U` | Per circuit definition | Not unused |
| 2 | `1IN-` | input | `OC_HI_REF_LOCAL_U` | Per circuit definition | Not unused |
| 3 | `1IN+` | input | `ISENSE_HI_LOCAL_U` | Per circuit definition | Not unused |
| 4 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 5 | `2IN+` | input | `OC_LO_REF_LOCAL_U` | Per circuit definition | Not unused |
| 6 | `2IN-` | input | `ISENSE_LO_LOCAL_U` | Per circuit definition | Not unused |
| 7 | `2OUT` | output | `OC_LO_U` | Per circuit definition | Not unused |
| 8 | `VCC` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |

## U202 — LMG1210RVRT

NC pins open; NC1 tied to HS; VSS/HS thermal pads must use separate copper islands; VIN tied to VDD in 5 V bypass mode.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 2 | `VIN` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 3 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 4 | `VDD` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 5 | `DHL` | input | `DT_DHL_V` | 88.7 kOhm 0.1% to VSS | Not unused |
| 6 | `DLH` | input | `DT_DLH_V` | 88.7 kOhm 0.1% to VSS | Not unused |
| 7 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 8 | `LO` | output | `GATE_LO_V` | Per circuit definition | Not unused |
| 9 | `HS` | power_in | `PH_V` | Per circuit definition | Not unused |
| 10 | `HO` | output | `GATE_HO_V` | Per circuit definition | Not unused |
| 11 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 12 | `HB` | power_in | `HB_V` | Per circuit definition | Not unused |
| 13 | `HS` | power_in | `PH_V` | Per circuit definition | Not unused |
| 14 | `NC1` | passive | `PH_V` | Per circuit definition | Not unused |
| 15 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 16 | `HS` | power_in | `PH_V` | Per circuit definition | Not unused |
| 17 | `BST` | passive | `BST_V` | Per circuit definition | Not unused |
| 18 | `EN_HI` | input | `DRV_EN_V` | 10 kOhm pulldown; disabled by default | Not unused |
| 19 | `PWM_LI` | input | `PWM_V_FILT` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 20 | `VSS_THERMAL_PAD` | power_in | `PGND` | Per circuit definition | Not unused |
| 21 | `HS_THERMAL_PAD` | power_in | `PH_V` | Per circuit definition | Not unused |

## Q203 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_HO_V` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `PH_V` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `PH_V` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `PH_V` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |

## Q204 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_LO_V` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `SHUNT_V_P` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `PH_V` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `SHUNT_V_P` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `PH_V` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `SHUNT_V_P` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `PH_V` | Per circuit definition | Not unused |

## U302 — INA241A2IDGKR

Pin 4 NC is tied to AGND per TI recommendation; REF1/REF2 share the buffered midpoint.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `IN-` | input | `INA_V_INN` | Per circuit definition | Not unused |
| 2 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 3 | `REF2` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 4 | `NC` | passive | `AGND` | Per circuit definition | Not unused |
| 5 | `OUT` | output | `ISENSE_V_RAW` | Per circuit definition | Not unused |
| 6 | `VS` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 7 | `REF1` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 8 | `IN+` | input | `INA_V_INP` | Per circuit definition | Not unused |

## U402 — TLV3202AIDGKR

Push-pull outputs go only to OR-gate inputs; never wire-OR.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `1OUT` | output | `OC_HI_V` | Per circuit definition | Not unused |
| 2 | `1IN-` | input | `OC_HI_REF_LOCAL_V` | Per circuit definition | Not unused |
| 3 | `1IN+` | input | `ISENSE_HI_LOCAL_V` | Per circuit definition | Not unused |
| 4 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 5 | `2IN+` | input | `OC_LO_REF_LOCAL_V` | Per circuit definition | Not unused |
| 6 | `2IN-` | input | `ISENSE_LO_LOCAL_V` | Per circuit definition | Not unused |
| 7 | `2OUT` | output | `OC_LO_V` | Per circuit definition | Not unused |
| 8 | `VCC` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |

## U203 — LMG1210RVRT

NC pins open; NC1 tied to HS; VSS/HS thermal pads must use separate copper islands; VIN tied to VDD in 5 V bypass mode.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 2 | `VIN` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 3 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 4 | `VDD` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 5 | `DHL` | input | `DT_DHL_W` | 88.7 kOhm 0.1% to VSS | Not unused |
| 6 | `DLH` | input | `DT_DLH_W` | 88.7 kOhm 0.1% to VSS | Not unused |
| 7 | `VSS` | power_in | `PGND` | Per circuit definition | Not unused |
| 8 | `LO` | output | `GATE_LO_W` | Per circuit definition | Not unused |
| 9 | `HS` | power_in | `PH_W` | Per circuit definition | Not unused |
| 10 | `HO` | output | `GATE_HO_W` | Per circuit definition | Not unused |
| 11 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 12 | `HB` | power_in | `HB_W` | Per circuit definition | Not unused |
| 13 | `HS` | power_in | `PH_W` | Per circuit definition | Not unused |
| 14 | `NC1` | passive | `PH_W` | Per circuit definition | Not unused |
| 15 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 16 | `HS` | power_in | `PH_W` | Per circuit definition | Not unused |
| 17 | `BST` | passive | `BST_W` | Per circuit definition | Not unused |
| 18 | `EN_HI` | input | `DRV_EN_W` | 10 kOhm pulldown; disabled by default | Not unused |
| 19 | `PWM_LI` | input | `PWM_W_FILT` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 20 | `VSS_THERMAL_PAD` | power_in | `PGND` | Per circuit definition | Not unused |
| 21 | `HS_THERMAL_PAD` | power_in | `PH_W` | Per circuit definition | Not unused |

## Q205 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_HO_W` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `PH_W` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `PH_W` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `PH_W` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `VBAT` | Per circuit definition | Not unused |

## Q206 — EPC2302

Pads 2/4/6 are source; 3/5/7 drain. Exposed top is internally source potential but is not a PCB electrical terminal.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `GATE` | input | `GATE_LO_W` | Per circuit definition | Not unused |
| 2 | `SOURCE` | power_in | `SHUNT_W_P` | Per circuit definition | Not unused |
| 3 | `DRAIN` | power_in | `PH_W` | Per circuit definition | Not unused |
| 4 | `SOURCE` | power_in | `SHUNT_W_P` | Per circuit definition | Not unused |
| 5 | `DRAIN` | power_in | `PH_W` | Per circuit definition | Not unused |
| 6 | `SOURCE` | power_in | `SHUNT_W_P` | Per circuit definition | Not unused |
| 7 | `DRAIN` | power_in | `PH_W` | Per circuit definition | Not unused |

## U303 — INA241A2IDGKR

Pin 4 NC is tied to AGND per TI recommendation; REF1/REF2 share the buffered midpoint.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `IN-` | input | `INA_W_INN` | Per circuit definition | Not unused |
| 2 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 3 | `REF2` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 4 | `NC` | passive | `AGND` | Per circuit definition | Not unused |
| 5 | `OUT` | output | `ISENSE_W_RAW` | Per circuit definition | Not unused |
| 6 | `VS` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 7 | `REF1` | input | `IREF_1V65` | Buffered IREF_1V65 | Not unused |
| 8 | `IN+` | input | `INA_W_INP` | Per circuit definition | Not unused |

## U403 — TLV3202AIDGKR

Push-pull outputs go only to OR-gate inputs; never wire-OR.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `1OUT` | output | `OC_HI_W` | Per circuit definition | Not unused |
| 2 | `1IN-` | input | `OC_HI_REF_LOCAL_W` | Per circuit definition | Not unused |
| 3 | `1IN+` | input | `ISENSE_HI_LOCAL_W` | Per circuit definition | Not unused |
| 4 | `GND` | power_in | `AGND` | Per circuit definition | Not unused |
| 5 | `2IN+` | input | `OC_LO_REF_LOCAL_W` | Per circuit definition | Not unused |
| 6 | `2IN-` | input | `ISENSE_LO_LOCAL_W` | Per circuit definition | Not unused |
| 7 | `2OUT` | output | `OC_LO_W` | Per circuit definition | Not unused |
| 8 | `VCC` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |

## D101 — SM8S30A



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `A` | passive | `PGND` | Per circuit definition | Not unused |
| 2 | `K` | passive | `VBAT` | Per circuit definition | Not unused |

## D201 — BAT46WJ,115



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `K` | passive | `HB_U` | Per circuit definition | Not unused |
| 2 | `A` | passive | `BST_U` | Per circuit definition | Not unused |

## D202 — BAT46WJ,115



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `K` | passive | `HB_V` | Per circuit definition | Not unused |
| 2 | `A` | passive | `BST_V` | Per circuit definition | Not unused |

## D203 — BAT46WJ,115



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `K` | passive | `HB_W` | Per circuit definition | Not unused |
| 2 | `A` | passive | `BST_W` | Per circuit definition | Not unused |

## U404 — SN74LVC32APWR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `1A` | input | `OC_HI_U` | Per circuit definition | Not unused |
| 2 | `1B` | input | `OC_LO_U` | Per circuit definition | Not unused |
| 3 | `1Y` | output | `OC_U` | Per circuit definition | Not unused |
| 4 | `2A` | input | `OC_HI_V` | Per circuit definition | Not unused |
| 5 | `2B` | input | `OC_LO_V` | Per circuit definition | Not unused |
| 6 | `2Y` | output | `OC_V` | Per circuit definition | Not unused |
| 7 | `GND` | power_in | `DGND` | Per circuit definition | Not unused |
| 8 | `3Y` | output | `OC_W` | Per circuit definition | Not unused |
| 9 | `3A` | input | `OC_HI_W` | Per circuit definition | Not unused |
| 10 | `3B` | input | `OC_LO_W` | Per circuit definition | Not unused |
| 11 | `4Y` | output | `OC_UV` | Per circuit definition | Not unused |
| 12 | `4A` | input | `OC_U` | Per circuit definition | Not unused |
| 13 | `4B` | input | `OC_V` | Per circuit definition | Not unused |
| 14 | `VCC` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |

## U405 — SN74LVC32APWR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `1A` | input | `OC_UV` | Per circuit definition | Not unused |
| 2 | `1B` | input | `OC_W` | Per circuit definition | Not unused |
| 3 | `1Y` | output | `OC_ALL` | Per circuit definition | Not unused |
| 4 | `2A` | input | `OC_ALL` | Per circuit definition | Not unused |
| 5 | `2B` | input | `FAULT_INJECT_FILT` | Per circuit definition | Not unused |
| 6 | `2Y` | output | `OC_FAULT_PRE` | Per circuit definition | Not unused |
| 7 | `GND` | power_in | `DGND` | Per circuit definition | Not unused |
| 8 | `3Y` | output | `NC` | Per circuit definition | Leave physically open |
| 9 | `3A` | input | `DGND` | Per circuit definition | Not unused |
| 10 | `3B` | input | `DGND` | Per circuit definition | Not unused |
| 11 | `4Y` | output | `NC` | Per circuit definition | Leave physically open |
| 12 | `4A` | input | `DGND` | Per circuit definition | Not unused |
| 13 | `4B` | input | `DGND` | Per circuit definition | Not unused |
| 14 | `VCC` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |

## U501 — LMR51610YFDBVR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `CB` | passive | `BUCK_CB` | Per circuit definition | Not unused |
| 2 | `GND` | power_in | `PGND` | Per circuit definition | Not unused |
| 3 | `FB` | input | `BUCK_FB` | Per circuit definition | Not unused |
| 4 | `EN` | input | `BUCK_EN` | Per circuit definition | Not unused |
| 5 | `VIN` | power_in | `VBAT` | Per circuit definition | Not unused |
| 6 | `SW` | power_out | `BUCK_SW` | Per circuit definition | Not unused |

## U502 — TPS7A2033PDBVR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `IN` | power_in | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 2 | `GND` | power_in | `DGND` | Per circuit definition | Not unused |
| 3 | `EN` | input | `5V_DRV` | Local decoupling listed in BOM and circuit definition | Not unused |
| 4 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 5 | `OUT` | power_out | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |

## U503 — OPA320AIDBVR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `OUT` | output | `IREF_PRE` | Per circuit definition | Not unused |
| 2 | `V-` | power_in | `AGND` | Per circuit definition | Not unused |
| 3 | `IN+` | input | `IREF_DIV` | Per circuit definition | Not unused |
| 4 | `IN-` | input | `IREF_PRE` | Per circuit definition | Not unused |
| 5 | `V+` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |

## U602 — SN74LVC1G17DBVR



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `NC` | NC | `NC` | Per circuit definition | Leave physically open |
| 2 | `A` | input | `DSHOT_PROTECTED` | Per circuit definition | Not unused |
| 3 | `GND` | power_in | `DGND` | Per circuit definition | Not unused |
| 4 | `Y` | output | `DSHOT_CAPTURE` | Per circuit definition | Not unused |
| 5 | `VCC` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |

## D601 — PESD3V3U1UL



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `K` | passive | `DSHOT_PROTECTED` | Per circuit definition | Not unused |
| 2 | `A` | passive | `DGND` | Per circuit definition | Not unused |

## D602 — LTST-C190KRKT



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `K` | passive | `STATUS_LED` | Per circuit definition | Not unused |
| 2 | `A` | passive | `STATUS_LED_ANODE` | Per circuit definition | Not unused |

## D701 — BAT54S,215



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `A1` | passive | `AGND` | Per circuit definition | Not unused |
| 2 | `K2` | passive | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 3 | `K1_A2` | passive | `VBUS_SENSE` | Per circuit definition | Not unused |

## D720 — BAT54S,215



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `A1` | passive | `AGND` | Per circuit definition | DNP as an entire component on Rev A |
| 2 | `K2` | passive | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | DNP as an entire component on Rev A |
| 3 | `K1_A2` | passive | `PHASE_VOLT_U_DNP` | Per circuit definition | DNP as an entire component on Rev A |

## D721 — BAT54S,215



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `A1` | passive | `AGND` | Per circuit definition | DNP as an entire component on Rev A |
| 2 | `K2` | passive | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | DNP as an entire component on Rev A |
| 3 | `K1_A2` | passive | `PHASE_VOLT_V_DNP` | Per circuit definition | DNP as an entire component on Rev A |

## D722 — BAT54S,215



| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `A1` | passive | `AGND` | Per circuit definition | DNP as an entire component on Rev A |
| 2 | `K2` | passive | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | DNP as an entire component on Rev A |
| 3 | `K1_A2` | passive | `PHASE_VOLT_W_DNP` | Per circuit definition | DNP as an entire component on Rev A |

## U601 — STM32G474VET6

Every unused GPIO has a unique NC_SPARE documentation net and is configured analog/no-pull in firmware.

| Pin | Datasheet name | Type | Net | Bias/decoupling | Unused treatment |
| ---: | --- | --- | --- | --- | --- |
| 1 | `PE2` | bidirectional | `DRV_EN_U` | 10 kOhm pulldown; disabled by default | Not unused |
| 2 | `PE3` | bidirectional | `DRV_EN_V` | 10 kOhm pulldown; disabled by default | Not unused |
| 3 | `PE4` | bidirectional | `DRV_EN_W` | 10 kOhm pulldown; disabled by default | Not unused |
| 4 | `PE5` | bidirectional | `FAULT_INJECT` | Per circuit definition | Not unused |
| 5 | `PE6` | bidirectional | `STATUS_LED` | Per circuit definition | Not unused |
| 6 | `VBAT` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
| 7 | `PC13` | bidirectional | `NC_SPARE_007` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 8 | `PC14` | bidirectional | `NC_SPARE_008` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 9 | `PC15` | bidirectional | `NC_SPARE_009` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 10 | `PF9` | bidirectional | `NC_SPARE_010` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 11 | `PF10` | bidirectional | `NC_SPARE_011` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 12 | `PF0` | bidirectional | `HSE_IN` | Per circuit definition | Not unused |
| 13 | `PF1` | bidirectional | `HSE_OUT` | Per circuit definition | Not unused |
| 14 | `PG10_NRST` | bidirectional | `NRST` | 10 kOhm pullup and 100 nF to ground | Not unused |
| 15 | `PC0` | bidirectional | `TEMP_U` | Per circuit definition | Not unused |
| 16 | `PC1` | bidirectional | `TEMP_V` | Per circuit definition | Not unused |
| 17 | `PC2` | bidirectional | `TEMP_W` | Per circuit definition | Not unused |
| 18 | `PC3` | bidirectional | `5V_MON` | Per circuit definition | Not unused |
| 19 | `PF2` | bidirectional | `NC_SPARE_019` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 20 | `PA0` | bidirectional | `ISENSE_U` | Per circuit definition | Not unused |
| 21 | `PA1` | bidirectional | `ISENSE_V` | Per circuit definition | Not unused |
| 22 | `PA2` | bidirectional | `ISENSE_W` | Per circuit definition | Not unused |
| 23 | `VSS` | power_in | `DGND` | Per circuit definition | Not unused |
| 24 | `VDD` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
| 25 | `PA3` | bidirectional | `VBUS_SENSE` | Per circuit definition | Not unused |
| 26 | `PA4` | bidirectional | `NC_SPARE_026` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 27 | `PA5` | bidirectional | `NC_SPARE_027` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 28 | `PA6` | bidirectional | `NC_SPARE_028` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 29 | `PA7` | bidirectional | `NC_SPARE_029` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 30 | `PC4` | bidirectional | `3V3_MON` | Per circuit definition | Not unused |
| 31 | `PC5` | bidirectional | `IREF_MON` | Per circuit definition | Not unused |
| 32 | `PB0` | bidirectional | `PHASE_VOLT_U_DNP` | Per circuit definition | Not unused |
| 33 | `PB1` | bidirectional | `PHASE_VOLT_V_DNP` | Per circuit definition | Not unused |
| 34 | `PB2` | bidirectional | `PHASE_VOLT_W_DNP` | Per circuit definition | Not unused |
| 35 | `VSSA` | power_in | `AGND` | Per circuit definition | Not unused |
| 36 | `VREF+` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 37 | `VDDA` | power_in | `3V3_ANALOG` | Local decoupling listed in BOM and circuit definition | Not unused |
| 38 | `PE7` | bidirectional | `NC_SPARE_038` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 39 | `PE8` | bidirectional | `NC_SPARE_039` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 40 | `PE9` | bidirectional | `NC_SPARE_040` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 41 | `PE10` | bidirectional | `NC_SPARE_041` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 42 | `PE11` | bidirectional | `NC_SPARE_042` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 43 | `PE12` | bidirectional | `NC_SPARE_043` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 44 | `PE13` | bidirectional | `NC_SPARE_044` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 45 | `PE14` | bidirectional | `NC_SPARE_045` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 46 | `PE15` | bidirectional | `NC_SPARE_046` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 47 | `PB10` | bidirectional | `NC_SPARE_047` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 48 | `VSS` | power_in | `DGND` | Per circuit definition | Not unused |
| 49 | `VDD` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
| 50 | `PB11` | bidirectional | `NC_SPARE_050` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 51 | `PB12` | bidirectional | `PWM_U` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 52 | `PB13` | bidirectional | `NC_SPARE_052` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 53 | `PB14` | bidirectional | `PWM_V` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 54 | `PB15` | bidirectional | `NC_SPARE_054` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 55 | `PD8` | bidirectional | `NC_SPARE_055` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 56 | `PD9` | bidirectional | `NC_SPARE_056` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 57 | `PD10` | bidirectional | `NC_SPARE_057` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 58 | `PD11` | bidirectional | `NC_SPARE_058` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 59 | `PD12` | bidirectional | `DSHOT_CAPTURE` | Per circuit definition | Not unused |
| 60 | `PD13` | bidirectional | `NC_SPARE_060` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 61 | `PD14` | bidirectional | `NC_SPARE_061` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 62 | `PD15` | bidirectional | `NC_SPARE_062` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 63 | `VSS` | power_in | `DGND` | Per circuit definition | Not unused |
| 64 | `VDD` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
| 65 | `PC6` | bidirectional | `NC_SPARE_065` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 66 | `PC7` | bidirectional | `OC_FAULT` | Per circuit definition | Not unused |
| 67 | `PC8` | bidirectional | `PWM_W` | 33 Ohm series and 100 kOhm local pulldown | Not unused |
| 68 | `PC9` | bidirectional | `NC_SPARE_068` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 69 | `PA8` | bidirectional | `NC_SPARE_069` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 70 | `PA9` | bidirectional | `NC_SPARE_070` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 71 | `PA10` | bidirectional | `NC_SPARE_071` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 72 | `PA11` | bidirectional | `NC_SPARE_072` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 73 | `PA12` | bidirectional | `NC_SPARE_073` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 74 | `VSS` | power_in | `DGND` | Per circuit definition | Not unused |
| 75 | `VDD` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
| 76 | `PA13` | bidirectional | `SWDIO` | Per circuit definition | Not unused |
| 77 | `PA14` | bidirectional | `SWCLK` | Per circuit definition | Not unused |
| 78 | `PA15` | bidirectional | `NC_SPARE_078` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 79 | `PC10` | bidirectional | `NC_SPARE_079` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 80 | `PC11` | bidirectional | `NC_SPARE_080` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 81 | `PC12` | bidirectional | `NC_SPARE_081` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 82 | `PD0` | bidirectional | `NC_SPARE_082` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 83 | `PD1` | bidirectional | `NC_SPARE_083` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 84 | `PD2` | bidirectional | `NC_SPARE_084` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 85 | `PD3` | bidirectional | `NC_SPARE_085` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 86 | `PD4` | bidirectional | `NC_SPARE_086` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 87 | `PD5` | bidirectional | `UART_TX` | Per circuit definition | Not unused |
| 88 | `PD6` | bidirectional | `UART_RX` | Per circuit definition | Not unused |
| 89 | `PD7` | bidirectional | `NC_SPARE_089` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 90 | `PB3` | bidirectional | `SWO` | Per circuit definition | Not unused |
| 91 | `PB4` | bidirectional | `NC_SPARE_091` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 92 | `PB5` | bidirectional | `NC_SPARE_092` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 93 | `PB6` | bidirectional | `NC_SPARE_093` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 94 | `PB7` | bidirectional | `NC_SPARE_094` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 95 | `PB8` | bidirectional | `BOOT0` | 100 kOhm pulldown | Not unused |
| 96 | `PB9` | bidirectional | `NC_SPARE_096` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 97 | `PE0` | bidirectional | `NC_SPARE_097` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 98 | `PE1` | bidirectional | `NC_SPARE_098` | Per circuit definition | Unique reserved net; configure analog/no-pull |
| 99 | `VSS` | power_in | `DGND` | Per circuit definition | Not unused |
| 100 | `VDD` | power_in | `3V3_LOGIC` | Local decoupling listed in BOM and circuit definition | Not unused |
