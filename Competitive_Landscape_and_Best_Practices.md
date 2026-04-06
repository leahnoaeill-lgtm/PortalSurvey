# Respiratory Therapy Provider Portals
## Competitive Landscape & Best Practices — Pre-Read for R&D Team

**Prepared for:** R&D Brainstorming Session
**Date:** March 31, 2026
**Read time:** ~20 minutes
**Purpose:** Know what the market already does so we can build what it doesn't.

---

## Why This Matters

Before we design the Arc Connect Provider Dashboard, we need to understand what HME clinicians are already using every day. Most HMEs managing respiratory patients are logging into **2-4 different manufacturer portals** just to check on their patients. That fragmentation is itself an opportunity — but we also need to learn from what these portals do well and where they fall short.

This document covers:
1. The major competitor portals and their capabilities
2. Revenue/reimbursement pathways that justify the dashboard investment
3. A feature-by-feature gap analysis showing where Arc Connect can differentiate
4. Best practices we should adopt vs. leapfrog

---

## The Competitive Landscape

### 1. ResMed AirView — The Gold Standard in Sleep/PAP

**What it is:** Cloud-based provider portal for managing CPAP/BiPAP/ASV and ventilation patients (Astral, Stellar devices). The dominant platform — **monitoring approximately 28 million patients globally with 26 million cloud-connected devices across 140 countries.**

**What they do well:**

| Feature | Details |
|---------|---------|
| **Cellular data transmission** | Therapy data auto-uploads ~1 hour post-session via built-in cellular modems. No patient action required. No Bluetooth dependency. |
| **Management by Exception** | "Action Groups" automatically filter patients based on adherence status. Clinicians see a prioritized worklist of who needs attention — not a raw patient list. |
| **One-click compliance reports** | Generates CMS-ready compliance documentation instantly. This is a massive time-saver for HMEs managing Medicare CPAP patients. |
| **Remote Assist** | Providers can remotely troubleshoot device issues across AirSense 11, AirCurve 11, AirMini, Astral, and Stellar — without an in-person visit. |
| **Care Check-In** | During the first 30 days, patients answer structured questions on their device or myAir app. Responses are visible to providers — a structured early-intervention workflow. |
| **Brightree integration** | Auto-enrolls compliant patients into resupply programs. Auto-files compliance reports into Brightree Document Management. Eliminates manual data entry between systems. |
| **Epic EHR integration** | Production integration via Data Exchange program. Patient enrollment flows from EHR into AirView; daily therapy effectiveness data flows back. |
| **myAir patient app** | 87% compliance rate among myAir users (vs. ~70% without). Reduces HME callbacks by up to 21%. Daily sleep scores, personalized ML-driven coaching tips. |

**What they've added recently (2025-2026):**

| Feature | Details |
|---------|---------|
| **Dawn AI Assistant** | Generative AI virtual health concierge for patients. 24/7 support — answers questions about sleep health, troubleshooting, mask fit, equipment maintenance. When accessed through myAir, Dawn uses the patient's own therapy data for personalized responses. |
| **Smart Comfort (FDA-cleared Dec 2025)** | First FDA-cleared AI-enabled medical device that recommends personalized CPAP comfort settings. Analyzes patient data to suggest optimal pressure/comfort settings. Limited US beta launched early 2026. |
| **Combined compliance + therapy reports** | Single report merging compliance status and clinical therapy data. |

**Where AirView falls short (our opportunity):**

| Gap | Arc Connect Opportunity |
|-----|------------------------|
| **No multi-channel alert escalation** | AirView alerts are dashboard-only. Clinicians must log in to see them. No email → SMS → supervisor cascade. Our Epic 4 (Adherence Alerting) with outbound push is differentiated. |
| **No usage-aware supply prediction** | Brightree integration is compliance-triggered enrollment, not smart forecasting. Doesn't factor in session frequency to predict circuit wear. Our Epic 7 is differentiated. |
| **No batch reporting** | Reports are patient-by-patient. No "generate reports for all 47 patients at once." Our Epic 6 is differentiated. |
| **No population health analytics** | No org-wide dashboards, benchmarking, or outcomes correlation. Our Epic 11 is differentiated. |
| **No provider-facing AI** | Dawn and Smart Comfort are patient-facing. No dropout prediction, no risk scoring for providers. Our Epics 10 and 14 are white space. |
| **No Rx/onboarding workflow** | AirView doesn't manage the intake-to-activation pipeline. Our Epic 9 is entirely new category. |
| **No telehealth integration** | No video call with live therapy data overlay. Our Epic 12 is differentiated. |

---

### 2. Philips Care Orchestrator — The Enterprise Workhorse

**What it is:** Cloud-based patient management platform covering CPAP/BiPAP, ventilation (Trilogy), and oxygen therapy. The second-largest platform behind AirView.

> **Important context:** Philips Respironics issued a massive recall in June 2021 (PE-PUR foam degradation) affecting millions of devices. This significantly disrupted their product lines and portal ecosystem. Their market position has been weakened — which creates opportunity.

**What they do well:**

| Feature | Details |
|---------|---------|
| **Configurable alerts** | Providers set thresholds (usage below 4 hours, high leak rates, high AHI) and receive alerts when patients fall out of compliance. More configurable than AirView's action groups. |
| **Remote device settings changes** | Push settings changes to newer connected devices without an in-person visit. |
| **Multi-device coverage** | Single portal covers PAP, ventilators (Trilogy), and oxygen concentrators — broader than AirView's PAP focus. |
| **DreamMapper patient app** | Daily therapy scores, coaching tips, educational content. Data feeds into Care Orchestrator for provider visibility. |
| **Predictive analytics** | Marketed risk stratification to identify patients likely to fail the 90-day compliance window. (Unclear how much is true ML vs. rules-based.) |
| **Resupply management** | Tracks when patients are eligible for mask, tubing, and filter replacements based on usage data and insurance schedules. |

**Also notable: EncoreAnywhere** — predecessor platform still used by smaller HMEs. Simpler interface, SD-card based data upload from older devices. Philips has been migrating users to Care Orchestrator.

**CoughAssist monitoring:** The Philips CoughAssist T70/E70 (mechanical insufflation-exsufflation — the same therapy category as BiWaze Cough) has historically relied on SD card data download rather than real-time cloud monitoring. Some integration into Care Orchestrator for newer connected models, but far less mature than their PAP monitoring. **This is directly relevant — our competitors in the MI-E space have weak remote monitoring.**

---

### 3. Hill-Rom / Baxter — The Vest (HFCWO)

**What it is:** The **VisiView Health Portal** and **Hillrom Connex App** for The Vest System (High Frequency Chest Wall Oscillation). Hill-Rom was acquired by Baxter in December 2021 for $10.5 billion. The VisiVest is the Bluetooth-connected version of The Vest, launched in 2016 as the world's first connected airway clearance system.

**What they offer:**
- Remote adherence monitoring for HFCWO therapy sessions via VisiView Health Portal (cloud-based)
- Session frequency, duration, pressure/intensity settings tracked
- Compliance reporting for insurance/payer requirements
- Hillrom Connex App tracks therapy data, medications, and spirometry
- Alert notifications for missed sessions or declining usage

**Why this matters to us:** The Vest is tracked manually in Arc Connect today (Vest Treatments goal). If we later integrate with HFCWO devices or offer better adherence tracking for patients using both BiWaze and Vest therapy, we have a combined view that Hill-Rom/Baxter can't match.

---

### 4. React Health (formerly 3B Medical) — The Budget Option

**What it is:** Provider portal for CPAP/BiPAP and oxygen concentrators. React Health rebranded from 3B Medical in 2022 and has since acquired Drive DeVilbiss' IntelliPAP line, Ventec Life Systems (VOCSN), and Invacare's respiratory assets. Less feature-rich than AirView or Care Orchestrator but growing aggressively through acquisition.

**What they offer:**
- Compliance/adherence tracking (usage hours, days used)
- Leak rate and AHI monitoring
- Automated compliance reporting (CMS 90-day windows)
- Patient alerts for non-compliance
- Bulk data export for billing

**Positioning:** Covers the essentials for HME compliance management. Used by smaller HMEs who don't need the full AirView feature set.

---

### 5. Breas Medical — The Ventilation Specialist

**What it is:** EveryWare / Vivo monitoring portal for Vivo ventilators (Vivo 45, Vivo 65).

**What they offer:**
- Remote monitoring of ventilator settings and patient usage
- Trend data for tidal volume, leak, respiratory rate, SpO2 (if oximetry connected)
- Alarm/alert history
- Remote configuration changes to ventilator settings

**Positioning:** Geared toward respiratory therapists managing complex life-support ventilator patients. More clinical depth than typical sleep portals. Niche player.

---

### 6. Lowenstein Medical — The European Player

**What it is:** prisma CLOUD for prisma series devices (sleep therapy and ventilation).

**What they offer:**
- Cloud-based remote monitoring
- Adherence/compliance data
- Therapy data trends and session-by-session reporting
- Alert notifications
- Primarily European and select international markets

**Positioning:** Strong in Europe, limited US presence. Their answer to AirView/Care Orchestrator.

---

### 7. Propeller Health (now part of ResMed) — The Inhaler Innovator

**What it is:** Sensor-based monitoring platform for asthma and COPD inhalers. Acquired by ResMed in **January 2019 for $225 million**. (Note: Propeller as a standalone operating entity has since been wound down, but ResMed retained the brand, IP, and technology assets.)

**What they pioneered (relevant patterns for us):**

| Innovation | Relevance to Arc Connect |
|------------|------------------------|
| **Medication adherence via sensor on inhaler** | We have session data from BiWaze devices — similar concept, different therapy |
| **Rescue inhaler usage spikes as exacerbation predictor** | Analogous: declining BiWaze session frequency or quality as health deterioration signal |
| **Environmental trigger correlation** | They overlaid air quality, pollen, weather data with inhaler usage. Could we overlay environmental data with respiratory therapy outcomes? |
| **Population dashboards with risk sorting** | Providers could sort/filter by adherence, exacerbation risk, rescue usage frequency |
| **EHR integration (Epic)** | Production integration for clinical workflow embedding |

**Key insight:** Propeller proved that **inhaler adherence monitoring improves outcomes AND is commercially viable**. ResMed acquired them to extend from sleep → respiratory. We're playing in the same adjacent space with airway clearance.

---

### 8. Masimo — The Vitals Powerhouse

**What it is:** SafetyNet and related platforms for remote patient monitoring, leveraging their industry-leading pulse oximetry.

**What they offer:**
- Continuous SpO2 monitoring, respiration rate, pleth variability index
- Real-time dashboards for clinical teams monitoring multiple patients
- Alarm/notification systems with threshold-based escalation
- Hospital-at-home workflows with telehealth escalation
- W1 wearable and Radius sensors for untethered monitoring

**Relevance:** Masimo is approaching remote respiratory monitoring from the vitals/monitoring side, not the therapy device side. If we integrate with wearable oximeters (Masimo or others), we could combine therapy adherence + continuous vitals in a way that neither Masimo nor ResMed currently offers.

---

### 9. Brightree / NikoHealth / DME Platforms

These aren't device portals — they're **HME business operations platforms** that many of our target customers already use:

| Platform | What It Does |
|----------|-------------|
| **Brightree** | Order/referral management, insurance eligibility verification, prior auth tracking, inventory management, billing, resupply automation. The "ERP for HMEs." Deep integration with ResMed AirView. |
| **NikoHealth** | Modern cloud-native alternative to Brightree. Order management, billing, inventory, compliance. Growing with smaller/mid-size HMEs. |
| **Bonafide/SnapWorx** | Resupply-focused platforms. Automated patient outreach for CPAP supply reordering. |

**Key insight for us:** We should NOT try to replace Brightree. We should **integrate with it.** If our dashboard can push data into Brightree (or NikoHealth), we become a seamless part of the HME's existing workflow rather than yet another tab to keep open.

---

## Revenue & Reimbursement: The Business Case

This section is critical. **A provider dashboard isn't just a clinical tool — it's a revenue enabler.**

### Remote Therapeutic Monitoring (RTM) Codes

CMS introduced RTM codes in 2022 specifically for therapy adherence and device usage monitoring. **CPT 98976 is designated for respiratory system monitoring.**

| CPT Code | Description | ~Reimbursement | Frequency |
|----------|-------------|----------------|-----------|
| **98975** | Initial setup of RTM device/software | ~$19.73 (2025) / $21.71 (2026) | One-time per episode |
| **98976** | RTM device supply — **respiratory system** | ~$43.02 (2025) | Per month |
| **98980** | RTM treatment management, first 20 min | ~$50.14 (2025) / $54.11 (2026) | Per month |
| **98981** | RTM treatment management, each addl 20 min | ~$39.14 (2025) / $41.42 (2026) | Per month (add-on) |

**Monthly revenue potential per monitored patient (2025 CMS rates):**
- **Base (98976 + 98980):** ~$93/month
- **With add-on (+ 98981):** ~$132/month (requires documented additional 20 min clinical time)
- **2026 rates will be higher** — e.g., 99454 rises from $43 to $52

### Remote Patient Monitoring (RPM) Codes

More established codes for physiologic data monitoring (SpO2, Heart Rate):

| CPT Code | Description | ~Reimbursement | Frequency |
|----------|-------------|----------------|-----------|
| **99453** | Initial setup & patient education | ~$19.73 (2025) / $21.71 (2026) | One-time |
| **99454** | Device supply with daily recordings | ~$43.02 (2025) / $52.11 (2026) | Per month |
| **99457** | RPM treatment management, first 20 min | ~$47.87 (2025) / $51.77 (2026) | Per month |
| **99458** | Each additional 20 min of management | ~$38.49 (2025) / $41.42 (2026) | Per month (add-on) |

> **Note:** CMS introduced new 2026 codes including 99445 (RPM supply for 2-15 days, $52.11) and 98979 (RTM management 10-19 min, ~$26.39), lowering billing eligibility thresholds. Verify current rates at [cms.gov/medicare/physician-fee-schedule](https://www.cms.gov/medicare/physician-fee-schedule/search).

### The HME Billing Reality

Here's the critical nuance the team needs to understand:

> **HMEs/DME suppliers generally cannot bill RPM/RTM codes directly.** CMS considers these clinical services billable under the Part B Physician Fee Schedule, not the DME MAC.

**Who CAN bill:** Physicians, NPs, PAs, clinical staff "incident to" a physician.

**Business models HMEs are pursuing:**

| Model | How It Works | Arc Connect Role |
|-------|-------------|-----------------|
| **Clinical partnership** | HME provides monitoring platform + data collection. Partner physician practice bills RPM/RTM codes. Revenue shared. | Dashboard generates documentation that supports billing. Tracks the 16-day data rule automatically. |
| **Employed clinician** | HME employs NPs/PAs who bill under PFS via a separate clinical entity. | Dashboard is the clinical tool they use to manage and document patient interactions. |
| **SaaS to physicians** | HME sells dashboard access to pulmonology practices, who bill the codes themselves. | Dashboard becomes a product we sell, not just a tool we use. |
| **Value-based contracts** | HME demonstrates reduced readmissions/improved compliance to negotiate better payer contracts. | Population analytics (Epic 11) provides the outcomes data to justify contracts. |

### The Revenue Math

For an HME monitoring **500 BiWaze patients** through a clinical partnership:

```
Monthly RTM revenue potential (2025 CMS rates):
  500 patients x $93/month (98976 + 98980) = $46,500/month

Annual potential: $558,000/year

Even at 50% revenue share with clinical partner:
  $279,000/year in new revenue for the HME

Even at 200 patients:
  $111,600/year in new revenue

Note: With add-on code (98981) consistently billed, this rises to
  500 patients x $132/month = $792,000/year
```

**This alone justifies the dashboard investment.** And it doesn't count the indirect revenue from better supply reorder compliance, reduced device returns, and patient retention.

### Key Requirements for RTM Billing

The dashboard MUST support these to enable billing:

| Requirement | Dashboard Feature |
|-------------|------------------|
| **16-day rule** | Data must be collected for 16+ of 30 days. Dashboard must track and flag patients below threshold. |
| **Documented patient consent** | Consent tracking built into patient profile. |
| **FDA-cleared device** | BiWaze Cough and Clear are already FDA-cleared. Check. |
| **Digital data collection** | Arc Connect already collects digitally via Bluetooth. Check. |
| **20 min clinical interaction documentation** | Dashboard must log clinician time spent per patient per month (for 98980 billing). |
| **Physician order** | Rx workflow (Epic 9) captures the physician order. |

---

## Feature-by-Feature Competitive Matrix

### How Arc Connect Dashboard stacks up against the field:

| Feature | ResMed AirView | Philips Care Orchestrator | Hill-Rom Vest | React Health | **Arc Connect Dashboard (Planned)** |
|---------|:---:|:---:|:---:|:---:|:---:|
| **Patient Census / List** | Yes (Action Groups) | Yes | Yes | Basic | **Yes — with adherence traffic light** |
| **Individual Patient Detail** | Yes | Yes | Limited | Basic | **Yes — full session data + vitals** |
| **Adherence Tracking** | Excellent | Good | Good | Basic | **Yes — Cough + Clear combined** |
| **Configurable Alerts** | Dashboard only | Configurable thresholds | Basic | Basic | **Multi-channel escalation (email/SMS/push)** |
| **One-Click Compliance Report** | Yes (best in class) | Yes | Yes | Yes | **Yes + batch generation** |
| **Batch Reporting** | No | No | No | Bulk export | **Yes — all patients at once** |
| **Remote Device Settings** | Yes (newer devices) | Yes | No | No | **Future (if BiWaze supports)** |
| **Supply Reorder Tracking** | Via Brightree | Yes | No | No | **Yes — usage-aware smart forecasting** |
| **Patient Reminders (SMS/Push)** | Limited (myAir) | Limited (DreamMapper) | No | No | **Yes — comprehensive engine** |
| **Rx / Onboarding Workflow** | No | No | No | No | **Yes — digital Rx to activation** |
| **Documentation Package Gen** | No | No | No | No | **Yes — LMN, ICD-10, consent auto-fill** |
| **Population Health Analytics** | No | Limited | No | No | **Yes — org-wide dashboards** |
| **AI Adherence Prediction** | No (patient-facing only) | Marketed, unclear depth | No | No | **Yes — provider-facing risk scoring** |
| **AI Therapy Optimization** | Smart Comfort (patient) | No | No | No | **Yes — provider suggestions** |
| **Telehealth w/ Live Data** | No | No | No | No | **Yes — video + therapy overlay** |
| **EMR/FHIR Integration** | Epic (custom) | HL7 (varies) | No | No | **Yes — FHIR R4 standards-based** |
| **RTM Billing Support** | Indirect | Indirect | No | No | **Yes — 16-day tracking, time logging** |
| **Patient Social/Engagement** | myAir scores + coaching | DreamMapper tips | No | No | **Yes — Reflections (unique)** |
| **MI-E / Cough Assist Monitoring** | No | Weak (SD card) | No | No | **Yes — core strength (real-time)** |
| **Airway Clearance (HFCWO+MI-E)** | No | No | HFCWO only | No | **Yes — Cough + Clear + Vest combined** |

### The Big Takeaway

**Nobody in the market combines:**
1. MI-E/airway clearance therapy monitoring (our core)
2. Multi-therapy combined view (Cough + Clear + Vest)
3. Provider-facing AI/predictive analytics
4. Full operational workflow (Rx intake → supply chain → billing support)
5. Patient engagement/social features (Reflections)

...in one platform. **This is genuinely differentiated.**

---

## Best Practices to Adopt

Based on what's working across the industry, here's what we should learn from:

### 1. "Management by Exception" (from ResMed AirView)
**Adopt this.** Don't show clinicians a flat list of 200 patients. Show them the 8 patients who need attention right now. AirView's "Action Groups" concept is proven at scale. Our adherence traffic light (red/yellow/green) captures this, but we should go further — **smart worklists that auto-prioritize** based on urgency, last contact date, and risk score.

### 2. Cellular/Automatic Data Upload (from ResMed)
**Aspire to this.** AirView's biggest advantage is that data flows automatically via cellular — zero patient effort. Arc Connect currently requires Bluetooth proximity + app interaction. Long-term, we should explore whether BiWaze devices can support cellular or Wi-Fi direct-to-cloud upload. Short-term, we need to handle data gaps gracefully (patient didn't sync ≠ patient didn't do therapy).

### 3. One-Click Compliance Reports (from ResMed/Philips)
**Adopt and improve.** Every HME clinician we talk to will benchmark us against AirView's one-click report. We must match this. Then exceed it with batch generation.

### 4. Configurable Alert Thresholds (from Philips Care Orchestrator)
**Adopt this.** Philips lets providers set their own thresholds rather than using fixed rules. Different HMEs have different workflows and risk tolerances. Our alert engine should be deeply configurable.

### 5. Environmental/Contextual Data Overlay (from Propeller Health)
**Explore this.** Propeller correlated inhaler usage with air quality, pollen, and weather data. For airway clearance patients, could we overlay local air quality index, humidity, or flu season data with therapy adherence? A spike in poor air quality days + a drop in therapy sessions = high-risk patient.

### 6. Structured Early-Intervention Workflows (from ResMed Care Check-In)
**Adopt this.** ResMed's Care Check-In sends structured questions to new patients during the first 30 days. Responses go to the provider. We should build a similar "new patient first 30 days" protocol into the dashboard — automated check-in questions pushed to the Arc Connect app at day 3, 7, 14, 21, 30.

### 7. Time-Logging for Billing (from RPM best practices)
**Build this in from day one.** If we want the dashboard to support RTM billing, we need clinician time tracking per patient per month. Every time a clinician opens a patient detail, starts reviewing data, or contacts a patient — the clock should be running (with manual override). This is boring but critical for revenue.

---

## Best Practices to Leapfrog

These are things nobody does well yet — our chance to define the standard:

### 1. Combined Therapy View
No portal shows MI-E + airway clearance + HFCWO + nebulizer + vitals in one view. Every competitor is siloed to their own device type. We can own the "whole respiratory patient" view.

### 2. Provider-Facing AI
ResMed's AI (Dawn, Smart Comfort) is entirely patient-facing. Philips markets "predictive analytics" but it's unclear how deep it goes. Nobody has a credible provider-facing AI that predicts dropout and recommends interventions. First mover advantage.

### 3. Operational Workflow Integration
No device manufacturer has built Rx intake → insurance verification → device assignment → setup → monitoring into their portal. They all stop at "monitor the device." We can own the full patient lifecycle.

### 4. Social/Community Features for Providers
Reflections is unique in the patient space. What if we extended the concept to providers? Shared clinical notes, "this intervention worked for this patient" insights shared across an HME's clinical team. A learning network.

### 5. Outcomes-Based Payer Reporting
Nobody is making it easy for HMEs to prove ROI to payers. If we can generate reports showing "patients monitored via Arc Connect have X% better adherence and Y% fewer ER visits," we become indispensable for value-based contracting.

---

## Discussion Questions for the Team

Bring these to the brainstorm:

### On Competitive Positioning
1. **Should we integrate with AirView/Care Orchestrator?** Many of our target HMEs already use these for their CPAP patients. If our dashboard could pull in PAP compliance data alongside BiWaze data, we become the unified respiratory view. Massive differentiator — but complex.
2. **How do we handle the Bluetooth gap?** AirView's cellular auto-upload is a huge UX advantage. Should we push for cellular/Wi-Fi connectivity in next-gen BiWaze hardware? What's the interim solution?
3. **Should we pursue an FDA-cleared AI feature like ResMed's Smart Comfort?** The regulatory burden is real, but so is the marketing value of "FDA-cleared AI."

### On Revenue
4. **Do we want to enable RTM billing or stay device/portal focused?** Building RTM billing support (time tracking, 16-day monitoring, documentation) adds scope but could be the #1 reason HMEs adopt the dashboard.
5. **Is there a SaaS revenue model here?** Beyond supporting our device sales, could we charge HMEs a per-patient-per-month fee for the dashboard?
6. **Should we partner with Brightree from day one?** ResMed's Brightree integration is a moat. Can we build our own, or should we integrate with Brightree/NikoHealth as a priority?

### On Differentiation
7. **What would make an HME switch from using AirView for everything?** We need to be honest — HME clinicians have limited screen real estate. What makes them open another tab?
8. **Is the "whole respiratory patient" view compelling enough?** If a patient uses BiWaze Cough + CPAP + Vest, and we're the only portal showing all three, does that alone win?
9. **Should we open-source an API for third-party integrations?** Let other device makers push data into our portal — becoming the platform, not just the product.

### On Technical Approach
10. **Can we ship a "zero-UI" MVP first?** A daily email to the HME clinician: "3 patients missed therapy yesterday, 2 supply orders due this week." No portal login required. Tests the value prop with minimal engineering.
11. **Should we build or buy for telehealth?** Twilio, Doxy.me, and Zoom for Healthcare all offer embeddable video. No need to build from scratch.
12. **What data are we NOT collecting today that we should be?** Symptom logs? Environmental data? Caregiver feedback? Every new data stream makes the AI more powerful.

---

## Appendix: Industry Trends to Watch

| Trend | Relevance | Timeline |
|-------|-----------|----------|
| **CMS expanding RTM coverage** | More therapy types becoming eligible for RTM reimbursement. Respiratory is already covered (98976). | Ongoing |
| **Value-based care contracts for DME** | Payers moving from fee-for-service to outcomes-based. HMEs that can prove better adherence will win preferred contracts. | 2-3 years |
| **Interoperability mandates (21st Century Cures)** | CMS pushing FHIR-based data exchange. Being FHIR-native from day one puts us ahead. | Now |
| **AI regulation in healthcare** | FDA evolving SaMD guidance. Provider decision support under enforcement discretion, but autonomous recommendations may require clearance. | Ongoing |
| **Hospital-at-home expansion** | Patients moving from inpatient to home faster. Home respiratory monitoring becomes more critical. | Now |
| **Wearable vitals integration** | Apple Watch, Oura, Garmin adding medical-grade SpO2 and respiratory rate. Rich data stream to overlay with therapy. | 1-2 years |
| **Generative AI in healthcare** | ResMed's Dawn shows the direction. Patient-facing AI assistants for therapy coaching, troubleshooting, and education. | Now |

---

## One-Page Summary for Quick Reference

```
THE MARKET TODAY:
├── ResMed AirView: King of sleep/PAP. ~28M patients. Cellular. Brightree.
│   Patient-facing AI (Dawn, Smart Comfort). No provider AI. No workflows.
├── Philips Care Orchestrator: #2 in PAP. Recall-weakened. Configurable
│   alerts. Remote settings. Limited predictive analytics.
├── Hill-Rom/Baxter Vest: HFCWO adherence. Basic portal. Niche.
├── React Health: Budget CPAP portal. Basic compliance. Smaller HMEs.
├── Breas/Lowenstein: Ventilation niche / Europe. Limited US relevance.
└── Propeller (ResMed): Inhaler adherence pioneer. Environmental overlay.
    Proves the monitoring-improves-outcomes thesis.

WHAT NOBODY DOES:
├── Combined MI-E + airway clearance + HFCWO + vitals in one view
├── Provider-facing AI (dropout prediction, risk scoring)
├── Full operational workflow (Rx → insurance → setup → monitor → supply)
├── RTM billing enablement built into the platform
├── Batch reporting across entire patient populations
└── Patient social/engagement features (Reflections)

ARC CONNECT'S PLAY:
"Own the airway clearance monitoring space, then expand to become
the unified respiratory command center for HMEs."

MONEY ON THE TABLE:
├── RTM billing: ~$93-132/patient/month (via clinical partnership, 2025 CMS rates)
├── Supply reorder compliance: Reduced lost revenue from missed reorders
├── Device retention: Better adherence = fewer returns = sustained revenue
└── SaaS potential: Per-patient-per-month platform fee to HMEs
```

---

*This research is a starting point. Bring your own market intelligence, customer conversations, and contrarian views to the brainstorm. The best ideas will come from combining what we've learned here with what you hear from HMEs every day.*
