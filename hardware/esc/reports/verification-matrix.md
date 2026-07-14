# ESC Rev A master verification matrix

Circuit revision: `ESC-REV-A-2026-07-12`. Generated `2026-07-13T06:25:35+00:00`.

| Test/group | Requirements | Result | Evidence |
| --- | --- | --- | --- |
| TB-000 / model-sanity | tool chain | **PASS** | [TB-000-qspice-smoke.cir](../sim/testbenches/TB-000-qspice-smoke.cir) |
| TB-101 / auxiliary-rails | ESC-REQ-020, ESC-REQ-025, ESC-REQ-026 | **BLOCKED** | [TB-101-lmr51610-startup.cir](../sim/testbenches/TB-101-lmr51610-startup.cir) |
| TB-102 / auxiliary-rails | ESC-REQ-021, ESC-REQ-022, ESC-REQ-023, ESC-REQ-025, ESC-REQ-028 | **BLOCKED** | [TB-102-rails-reference.cir](../sim/testbenches/TB-102-rails-reference.cir) |
| TB-201 / reference-sensing | ESC-REQ-030, ESC-REQ-031, ESC-REQ-032 | **BLOCKED** | [TB-201-ina241a2-dc.cir](../sim/testbenches/TB-201-ina241a2-dc.cir) |
| TB-202 / reference-sensing | ESC-REQ-033, ESC-REQ-035 | **PASS** | [TB-202-ina241a2-pwm-recovery.cir](../sim/testbenches/TB-202-ina241a2-pwm-recovery.cir) |
| TB-301 / overcurrent | ESC-REQ-034, ESC-REQ-035, ESC-REQ-036, ESC-REQ-037 | **BLOCKED** | [TB-301-overcurrent-window.cir](../sim/testbenches/TB-301-overcurrent-window.cir) |
| TB-401 / vbus-adc-protection | ESC-REQ-040, ESC-REQ-041 | **PASS** | [TB-401-vbus-protection.cir](../sim/testbenches/TB-401-vbus-protection.cir) |
| TB-501 / loss-budget | ESC-REQ-006, ESC-REQ-061 | **PASS** | [TB-501-loss-budget.cir](../sim/testbenches/TB-501-loss-budget.cir) |
| TB-601 / half-bridge-envelope | ESC-REQ-013, ESC-REQ-014, ESC-REQ-016, ESC-REQ-017 | **PASS** | [TB-601-lmg1210-pwm-mode.cir](../sim/testbenches/TB-601-lmg1210-pwm-mode.cir) |
| TB-602 / half-bridge-envelope | ESC-REQ-013, ESC-REQ-014, ESC-REQ-017 | **BLOCKED** | [TB-602-lmg1210-independent-mode.cir](../sim/testbenches/TB-602-lmg1210-independent-mode.cir) |
| TB-701 / gan-double-pulse | ESC-REQ-011, ESC-REQ-012, ESC-REQ-014, ESC-REQ-061 | **FAIL** | [TB-701-gan-double-pulse-official.cir](../sim/testbenches/TB-701-gan-double-pulse-official.cir) |
| TB-700 / model-sanity | ESC-REQ-010, ESC-REQ-011, ESC-REQ-012 | **BLOCKED** | [TB-700-epc2302-model-sanity.cir](../sim/testbenches/TB-700-epc2302-model-sanity.cir) |
| TB-710 / gan-double-pulse | ESC-REQ-011, ESC-REQ-012, ESC-REQ-061 | **FAIL** | [TB-710-gan-rg4p7.cir](../sim/testbenches/TB-710-gan-rg4p7.cir) |
| TB-711 / gan-double-pulse | ESC-REQ-011, ESC-REQ-012, ESC-REQ-061 | **FAIL** | [TB-711-gan-rg10.cir](../sim/testbenches/TB-711-gan-rg10.cir) |
| TB-712 / gan-double-pulse | ESC-REQ-011, ESC-REQ-012, ESC-REQ-061 | **FAIL** | [TB-712-gan-rg10-snubber.cir](../sim/testbenches/TB-712-gan-rg10-snubber.cir) |
| TB-713 / gan-double-pulse | ESC-REQ-011, ESC-REQ-012, ESC-REQ-061 | **PASS** | [TB-713-gan-rg10-gsclamp.cir](../sim/testbenches/TB-713-gan-rg10-gsclamp.cir) |
| HW-001 layout parasitics/double pulse | ESC-REQ-011…018, ESC-REQ-061 | **PENDING BENCH** | Fabricated PCB and differential/gate probes required |
| HW-002 thermal/current rating | ESC-REQ-006…007, ESC-REQ-030, ESC-REQ-061 | **PENDING BENCH** | Forced-air thermal ramp required |
| HW-003 EMI and DShot immunity | ESC-REQ-035, ESC-REQ-046…047, ESC-REQ-061 | **PENDING BENCH** | LISN/near-field/signal injection required |
| HW-004 motor/FOC/propeller | ESC-REQ-061 | **PENDING BENCH** | Motor identification and staged contained testing required |

Electrical prerequisite for the SKiDL/KiCad release gate: **CLOSED**. The release script separately checks model presence and full source readiness.
