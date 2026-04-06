-- Arc Connect HME Customer Discovery Survey Schema

-- Survey respondent (one row per completed survey)
CREATE TABLE IF NOT EXISTS survey_responses (
    id SERIAL PRIMARY KEY,
    submitted_at TIMESTAMP DEFAULT NOW(),

    -- Section 1: Company Profile
    company_name TEXT,
    company_locations TEXT,
    patient_count TEXT,
    clinician_count TEXT,
    office_staff_count TEXT,
    equipment_types TEXT,       -- JSON array of selected options
    geographic_area TEXT,
    current_software TEXT,

    -- Section 2: Prescription & Referral Intake
    referral_methods TEXT,      -- JSON array of selected options
    referral_info_included TEXT, -- JSON array
    referral_info_missing TEXT,
    intake_role TEXT,
    intake_steps TEXT,
    intake_duration TEXT,
    intake_pain_points TEXT,
    intake_tools TEXT,

    -- Section 3: Insurance Verification & Prior Auth
    insurance_role TEXT,
    insurance_verification_steps TEXT,
    prior_auth_determination TEXT,
    prior_auth_documentation TEXT,  -- JSON array
    prior_auth_duration TEXT,
    prior_auth_denial_rate TEXT,
    insurance_pain_points TEXT,

    -- Section 4: Scheduling the Home Visit
    scheduling_role TEXT,
    scheduling_method TEXT,
    scheduling_tools TEXT,
    scheduling_lead_time TEXT,
    scheduling_info_needed TEXT,
    clinician_assignment_method TEXT,
    schedule_change_handling TEXT,
    scheduling_pain_points TEXT,

    -- Section 5: Equipment Ordering & Inventory
    equipment_order_role TEXT,
    equipment_order_timing TEXT,
    equipment_order_method TEXT,
    equipment_source TEXT,
    inventory_tracking_method TEXT,
    serial_tracking_method TEXT,
    supply_reorder_process TEXT,
    supply_reorder_initiator TEXT,
    supply_need_detection TEXT,
    patient_supply_request_method TEXT,
    equipment_pain_points TEXT,

    -- Section 6: Clinician Setup & Training
    setup_visit_role TEXT,
    equipment_knowledge_source TEXT,
    setup_knowledge_source TEXT,
    setup_visit_activities TEXT,  -- JSON array
    visit_documentation_method TEXT,
    visit_duration TEXT,
    setup_challenges TEXT,
    training_wishlist TEXT,

    -- Section 7: Claims & Billing
    claims_role TEXT,
    claims_system TEXT,
    claims_info_required TEXT,  -- JSON array
    proof_of_delivery_method TEXT,
    common_denial_reasons TEXT,
    denial_handling_process TEXT,
    billing_pain_points TEXT,

    -- Section 8: 13-Month Capped Rental
    capped_rental_role TEXT,
    milestone_documentation TEXT,
    continued_use_collection TEXT,
    usage_data_collection_methods TEXT,  -- JSON array
    insurance_data_submitted TEXT,       -- JSON array
    nonadherence_handling TEXT,
    rental_timeline_tracking TEXT,
    capped_rental_challenges TEXT,

    -- Section 9: Communication with Referring Providers
    provider_comm_role TEXT,
    provider_comm_method TEXT,
    info_shared_with_provider TEXT,  -- JSON array
    sharing_frequency TEXT,
    provider_preferred_format TEXT,
    provider_info_wishlist TEXT,
    provider_comm_pain_points TEXT,

    -- Section 10: Audits & Compliance
    audit_types TEXT,
    audit_documentation TEXT,      -- JSON array
    documentation_storage TEXT,
    audit_retrieval_time TEXT,
    audit_gaps TEXT,
    audit_improvement_wishlist TEXT,

    -- Section 11: Ideal System & Wishlist
    ideal_system_description TEXT,
    top_3_frustrations TEXT,
    feature_rankings TEXT,         -- JSON object of feature:rank
    integration_importance TEXT,
    auto_data_collection_value TEXT,
    switching_criteria TEXT,
    additional_comments TEXT,

    -- Contact
    contact_name TEXT,
    contact_phone TEXT,
    contact_email TEXT,

    -- Tracking
    ip_address TEXT,
    user_agent TEXT,
    referrer TEXT
);

-- Visitor tracking (every page view, whether or not they submit)
CREATE TABLE IF NOT EXISTS visitor_log (
    id SERIAL PRIMARY KEY,
    visited_at TIMESTAMP DEFAULT NOW(),
    ip_address TEXT,
    user_agent TEXT,
    referrer TEXT,
    page TEXT,
    session_id TEXT,
    submitted BOOLEAN DEFAULT FALSE,

    -- Client-side data (sent via JS beacon)
    screen_width INTEGER,
    screen_height INTEGER,
    viewport_width INTEGER,
    viewport_height INTEGER,
    timezone TEXT,
    language TEXT,
    platform TEXT,
    is_touch BOOLEAN,
    color_depth INTEGER,
    utm_source TEXT,
    utm_medium TEXT,
    utm_campaign TEXT,
    utm_term TEXT,
    utm_content TEXT,
    time_on_page_seconds INTEGER
);
