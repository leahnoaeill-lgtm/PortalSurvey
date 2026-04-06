# Arc Connect Dashboard — Session Handover

**Last Updated:** March 31, 2026
**Session:** Initial Planning + R&D Kickoff Prep

---

## What Was Accomplished This Session

### 0a. Competitive Landscape & Best Practices Created
Created `Competitive_Landscape_and_Best_Practices.md` — comprehensive market analysis covering:
- 9 competitor/adjacent platforms analyzed (ResMed AirView, Philips Care Orchestrator, Hill-Rom Vest, React Health, Breas, Lowenstein, Propeller Health, Masimo, Brightree/NikoHealth)
- Feature-by-feature competitive matrix (20+ features compared)
- RTM/RPM reimbursement analysis with CPT codes (98975, 98976, 98980, 98981) and revenue math ($105-115/patient/month)
- HME billing models (clinical partnership, employed clinician, SaaS, value-based)
- Best practices to adopt vs. leapfrog
- 12 discussion questions for the brainstorm
- Industry trends to watch

Key finding: **Nobody combines MI-E monitoring + operational workflows + provider AI + RTM billing support.** This is genuine white space.

### 0b. R&D Kickoff Brief Created
Created `RnD_Kickoff_Brief.md` — a pre-read document for the R&D team's kickoff brainstorming session. Written at the "Epic level" to map directly to Jira. Covers:
- 14 Epics across 3 Releases with sprint estimates
- Visual roadmap (12 months)
- ASCII mockups of key screens (Patient Census, Supply Dashboard)
- "Ideas to Brainstorm" section with 20+ open-ended prompts across patient, provider, business, and wild-idea categories
- Quick reference of all data the app currently collects (so engineers understand what we're working with)
- Epic Summary Card appendix ready for Jira import
- Deliberately inspiring and open-ended tone to spark conversation, not prescribe solutions

### 1. Full Product Review
Reviewed all available Arc Connect materials:
- **ARC CONNECT PATIENT GUIDE.pdf** — 2-page quick reference for patients & caregivers
- **22 App Screenshots (IMG_3716–3737)** — Complete walkthrough of the Arc Connect mobile app v1.1.6 (Staging build AC011)
- **ARC Connect Limited Launch Overview.pptx** — (Available but binary format, not parsed in detail)
- **Arc Connect Training Overview for HMEs LL V4.pptx** — (Available but binary format, not parsed in detail)
- **Arc Connect User Manual_Clean.docx** — (Available but binary format, not parsed in detail)

### 2. Key Product Understanding Captured

**Arc Connect Mobile App (v1.1.6) Feature Set:**
- Device linking via QR code (BiWaze Cough + BiWaze Clear)
- Dashboard with daily/weekly therapy tracking (Cough, Clear, Vest, Breathing, Sleep, Steps)
- Configurable goals per device/therapy type
- Insights with Day/Week/Month/Year views + adherence percentages
- Rich session data: BiWaze Cough shows Auto mode, cycles, osc, pressures (cmH2O), Peak Exp Flow (lpm)
- Rich session data: BiWaze Clear shows full(AUTO) mode, PEP/OSC/NEB phases, duration, pressures
- Vitals integration: SpO2 (%) and Heart Rate (BPM) via Apple Health Connect
- PDF report generation with configurable date ranges, therapy selection, and metric trending
- Reflections social feature: posts, photos, Weekly Summary badges, likes, comments, privacy controls
- Remote Control for BiWaze Cough via Bluetooth (play/pause/stop, real-time curves)
- Settings: My Devices, My Goals, Notifications, Data Sharing, Biometric Security

**Demo user in screenshots:** "Jane Doe" with BiWaze Cough (SN: CNS21A433) and BiWaze Clear, testing week of Mar 23-29, 2026

### 3. Comprehensive Project Plan Created
Created `ArcConnect_Dashboard_Project_Plan.md` with:
- **4 Phases** spanning 18 months
- **Phase 1 (Months 1-4):** Patient Census, Patient Detail View, Adherence Alerts, Device Fleet Management, Report Center
- **Phase 2 (Months 5-7):** Supply Reorder Automation, Reminder Engine, Prescription/Onboarding Workflow
- **Phase 3 (Months 8-12):** AI Adherence Prediction, Population Analytics, Telehealth, Therapy Optimization, EMR/FHIR Integration
- **Phase 4 (Months 12-18):** Multi-device support, Patient Self-Service Portal, Payer Portal, Physician Referral Portal
- **4 POC Specifications** with scope, technical approach, success criteria, and effort estimates
- Architecture diagram, tech stack recommendations, team requirements, risk register, success metrics, regulatory guidance

---

## Files in This Directory

| File | Purpose |
|------|---------|
| `ArcConnect_Dashboard_Project_Plan.md` | **Main deliverable** — Full R&D project plan with POCs |
| `RnD_Kickoff_Brief.md` | **Pre-read for R&D team** — Epic-level plan for brainstorming kickoff |
| `Competitive_Landscape_and_Best_Practices.md` | **Pre-read for R&D team** — Market analysis, competitor portals, reimbursement, best practices |
| `ArcConnect_Dashboard_RnD_Package.html` | **Shareable file** — All 3 documents combined into styled HTML (open in browser, Cmd+P to save as PDF) |
| `build_shareable.py` | Utility script — regenerates the HTML package if any source .md files are updated |
| `Session_Handover.md` | **This file** — Context for continuing work |
| `ARC CONNECT PATIENT GUIDE.pdf` | Source material — Patient quick reference guide |
| `ARC Connect Limited Launch Overview.pptx` | Source material — Limited launch overview deck |
| `Arc Connect Training Overview for HMEs LL V4.pptx` | Source material — HME training deck |
| `Arc Connect User Manual_Clean.docx` | Source material — User manual |
| `App_Images/` | Source material — 22 screenshots of Arc Connect app v1.1.6 |

---

## Key Decisions & Assumptions

1. **HIPAA compliance is non-negotiable** — all architecture decisions assume PHI handling
2. **FDA SaMD risk is low for Phase 1-2** (display/workflow only) but Phase 3 AI features need RA review
3. **The existing Arc Connect backend/API is the data source** — dashboard reads from the same data store the mobile app writes to
4. **Multi-tenant architecture** — each HME is an isolated org from day one
5. **React + TypeScript frontend** recommended (matches common medical device industry talent pool)
6. **AWS HIPAA-eligible services** as cloud platform (BAAs available for all needed services)

---

## Recommended Next Steps

### Immediate (Next Session)
- [ ] Review the .pptx and .docx files in detail (require conversion to readable format) for additional context on HME workflows, limited launch scope, and training materials
- [ ] Validate assumptions about Arc Connect backend API capabilities
- [ ] Identify 2-3 HME pilot partners for co-design of Phase 1

### Short-term
- [ ] Create detailed wireframes/mockups for Phase 1 screens (Patient Census, Patient Detail, Adherence Dashboard)
- [ ] Define API contract between dashboard and Arc Connect backend
- [ ] Begin HIPAA security architecture review
- [ ] Set up development environment and CI/CD pipeline
- [ ] Start POC 1 (Patient Census MVP)

### Medium-term
- [ ] User research with HME staff to validate workflow assumptions in Phase 2
- [ ] Begin regulatory assessment for Phase 3 AI features
- [ ] Evaluate EMR integration partners and FHIR implementation guides

---

## Open Questions for R&D Leadership

1. **Data architecture:** Does the current Arc Connect backend expose a provider-scoped API, or does the dashboard need its own data pipeline?
2. **Patient consent model:** How will patient consent for HME data access be managed — in the mobile app during onboarding, or separately?
3. **Limited Launch scope:** Does the limited launch (referenced in the pptx) affect which HMEs can be pilot partners for the dashboard?
4. **Brightree integration:** Do the target HME partners use Brightree for inventory/billing, or other systems?
5. **BiWaze Clear data:** The Clear session data includes PEP/OSC/NEB phase breakdowns — is this granularity needed in the provider view, or is summary sufficient for Phase 1?
6. **Vest therapy devices:** Vest Treatments are tracked manually in the app — are there plans to connect specific vest devices (e.g., via Bluetooth), or will vest data always be manual entry?

---

## Context That May Be Lost Between Sessions

- The Arc Connect app is built by **ABMRC, LLC** (ABM Respiratory Care)
- Support contact: 1-877-ABM-RC01 (877-226-7201) | www.abmrc.com
- App version reviewed: **1.1.6 — Staging (AC011)**
- The "Reflections" feature is a social/community component (unique differentiator vs competitors)
- BiWaze Cough supports **Remote Control via Bluetooth** from the app (not just data sync)
- The app integrates with **Apple Health Connect** for SpO2 and Heart Rate data
- PDF reports are already generated in the app — the dashboard should leverage the same report engine
- The PRTN number from the patient guide is: PRTN-526971071-13 Rev 1.0 JAN-2026

---

*Update this file at the end of each working session to ensure continuity.*
