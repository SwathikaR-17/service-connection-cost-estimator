# P17 – Scope and Acceptance Criteria

**Project:** Service Connection Cost Estimator  
**Client / Domain:** TGSPDCL  
**Program:** ZenCube  
**Document Status:** Proposed – Pending Domain Expert Approval  
**Version:** 1.0

## 1. Project Overview

The objective of this project is to develop a consumer-facing electricity service connection cost estimator along with a utility-side revenue analytics dashboard.

The system will help consumers understand the estimated cost of obtaining a new electricity connection through an itemised breakdown. It will also provide utility administrators with insights into revenue patterns across geographical areas and consumer categories.

The prototype will use synthetic consumer and connection data. Pricing rules used in the demonstration will be illustrative and must not be represented as official TGSPDCL tariffs.

## 2. Project Scope

### 2.1 In Scope

**A. Consumer Cost Estimator**
- Collect the required inputs for a new electricity service connection.
- Calculate an estimated connection cost using configurable pricing rules.
- Display an itemised breakdown of the estimated charges.
- Allow users to export or download the estimate.

**B. Utility Revenue Analytics**
- Display revenue-related insights using synthetic consumer and connection data.
- Provide revenue analysis by geographical area.
- Provide revenue analysis by consumer category.
- Present the insights through suitable dashboards and visualisations.

**C. Data and Pricing**
- Maintain consumer categories and pricing rules in the database.
- Use illustrative pricing rules for the prototype.
- Use synthetic data for demonstration and analytics.
- Ensure that the demo data does not contain real consumer records.

### 2.2 Out of Scope

Unless explicitly approved as an additional requirement, the following are excluded:

- Processing actual electricity connection applications.
- Online payments or payment gateway integration.
- Integration with official TGSPDCL systems or live consumer databases.
- Use of actual consumer information.
- Claiming that estimated costs are official tariffs or final payable amounts.
- Real-time electricity consumption monitoring or smart meter integration.

## 3. Proposed Demo Scenario

The demonstration will cover the following workflow:

**Scenario 1: Consumer Cost Estimation**

1. A consumer opens the application.
2. The consumer enters the required connection details.
3. The system applies the configured illustrative pricing rules.
4. The system generates an estimated total cost.
5. The consumer views an itemised breakdown.
6. The consumer downloads or exports the estimate.

**Scenario 2: Utility Revenue Analytics**

1. An administrator opens the analytics dashboard.
2. The system loads the synthetic consumer and connection dataset.
3. The administrator views revenue-related insights.
4. The administrator analyses the data by geographical area and consumer category.

## 4. Acceptance Criteria

The prototype will be considered functionally acceptable when the following conditions are met:

### Consumer Cost Estimator
- [ ] Users can enter all agreed connection details.
- [ ] The system validates required inputs.
- [ ] The system calculates estimates using the configured pricing rules.
- [ ] The estimate displays an itemised cost breakdown.
- [ ] The displayed total matches the sum of the applicable breakdown components.
- [ ] Users can export or download the generated estimate.
- [ ] The estimate clearly indicates that the pricing is illustrative.

### Utility Revenue Analytics
- [ ] The dashboard displays insights using synthetic data.
- [ ] Revenue data can be analysed by geographical area.
- [ ] Revenue data can be analysed by consumer category.
- [ ] Dashboard values correspond to the underlying dataset.
- [ ] The dashboard displays meaningful visualisations.

### Data and Reliability
- [ ] The application uses synthetic demonstration data.
- [ ] No real consumer records or personally identifiable consumer information are used.
- [ ] Pricing rules are configurable and maintained separately from the frontend.
- [ ] The application handles invalid or missing inputs appropriately.

## 5. Decisions Requiring Domain Expert Confirmation

The following points must be discussed and finalised during the kickoff:

| Area | Decision Required |
|---|---|
| Consumer inputs | What details are required to generate an estimate? |
| Cost components | Which charges should appear in the breakdown? |
| Pricing rules | What illustrative rules and values should be used? |
| Consumer categories | Which categories should be supported? |
| Geographical analysis | What geographical levels should be displayed? |
| Revenue metrics | Which metrics should be included in the dashboard? |
| Export | Which export format is expected? |
| Demo | Are there any mandatory demonstration scenarios? |

## 6. Approval and Sign-off

**Domain Expert:** [Name]

**Approval Status:** Pending

**Feedback / Changes Required:** [To be recorded]

**Approved Scope Version:** [Version]

**Approval Date:** [Date]

**Program Manager:** [Name]

**Meeting Date:** [Date]

The scope and acceptance criteria documented above will serve as the shared reference for implementation and demonstration after approval by the Domain Expert.
