---
title: BOM Curation Workflow
type: synthesis
created: 2026-06-28
updated: 2026-06-28
sources: ["[[src-quadbee-v1-excel-bom]]", "[[src-quadbee-v1-bom]]"]
tags: [bom, workflow, curation]
---

# BOM Curation Workflow

Use the Excel workbook as the live purchasing tracker and the wiki as the durable engineering record.

## Files

| File | Purpose |
| --- | --- |
| `raw/QuadBee_v1.0_BOM.xlsx` | Immutable raw Excel source. Do not edit. |
| `bom/QuadBee_v1.0_Curated_BOM.xlsx` | Working curation workbook for prices, vendors, status, URLs, and verification dates. |
| [[QuadBee Component Specs]] | Durable selected specs and compatibility notes. |
| [[Open Questions]] | Unresolved verification items before buying/flying. |

## Workbook Columns To Maintain

- `Status`: Candidate, Selected, Ordered, Received, Installed, or Rejected.
- `Priority`: Core, Optional, Alternative, Consumable, Tool, or Research.
- `Purchase URL`: exact listing used for the decision.
- `Vendor`: store or manufacturer.
- `Verified Date`: date the listing/spec was checked.
- `Wiki Page`: page that explains the part or subsystem.
- `Curation Notes`: why the part was selected, rejected, or still uncertain.

## Rule For Specs

The workbook can hold lots of detail. The wiki specs page should hold only stable, decision-relevant specs:

- electrical compatibility
- firmware/protocol compatibility
- connector and mounting requirements
- legal or safety constraints
- weight/current/thermal limits
- confirmed substitutions

## Review Loop

Before ordering parts:

1. Filter the workbook to `Status = Candidate`.
2. Resolve all `Priority = Core` rows first.
3. Check [[Open Questions]].
4. Move chosen parts to `Selected`.
5. Record exact vendor URLs and verified date.
6. Update [[QuadBee Component Specs]] for any selected spec that affects the build.

