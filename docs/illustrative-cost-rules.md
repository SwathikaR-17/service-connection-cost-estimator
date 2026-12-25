# Illustrative Cost Rules – Service Connection Cost Estimator

**Project:** Service Connection Cost Estimator  
**Selected Challenge:** Auto Connection Cost Estimator  
**Department:** TGSPDCL  
**Document Status:** Proposed – Pending Review and Approval  
**Version:** 1.0

## 1. Purpose

This document defines a small set of illustrative pricing rules for demonstrating the electricity service connection cost estimation workflow.

The rules are fictional and intended exclusively for prototype development, testing and demonstration. They do not represent official TGSPDCL tariffs, government-approved charges or actual connection costs.

## 2. Proposed Cost Components

The estimated connection cost will consist of three components:

1. Base Component
2. Load-Based Component
3. Distance-Based Component

### Rule 1: Base Component

A fixed demonstration amount will be applied to every valid estimate.

**Illustrative value:** ₹500 per estimate.

### Rule 2: Load-Based Component

The load-based component will depend on the electrical load requested by the consumer.

**Illustrative rate:** ₹1,000 per kW.

Formula:

Load Component = Requested Load (kW) × ₹1,000

### Rule 3: Distance-Based Component

An additional demonstration amount will be applied according to the assumed distance from existing electricity infrastructure.

| Assumed Distance | Illustrative Amount |
|---|---:|
| 0–50 metres | ₹0 |
| 51–100 metres | ₹750 |
| Above 100 metres | ₹1,500 |

The distance is an input for demonstration purposes. It does not represent an actual GPS-based pole-distance measurement.

## 3. Calculation Formula

Estimated Cost = Base Component + Load Component + Distance Component

### Example Calculation

Consider a consumer requesting a 2 kW connection with an assumed infrastructure distance of 75 metres.

| Component | Calculation | Amount |
|---|---|---:|
| Base Component | Fixed amount | ₹500 |
| Load Component | 2 × ₹1,000 | ₹2,000 |
| Distance Component | 51–100 metre slab | ₹750 |
| **Total Estimated Cost** | | **₹3,250** |

The final amount is a fictional demonstration estimate.

## 4. Input Validation Rules

- Requested load must be a positive numeric value.
- Distance must be a non-negative numeric value.
- Missing or invalid inputs must not generate an estimate.
- The distance-based component must follow the defined distance slabs.
- The calculation must use the same rules consistently for every estimate.

## 5. Calculation and Presentation Requirements

- Each component must be displayed separately.
- The total must equal the sum of all applicable components.
- All monetary values must be displayed in Indian Rupees (₹).
- The pricing rules should be configurable independently of the frontend.
- The estimate must clearly display the disclaimer:

"All amounts shown are illustrative demonstration values and do not represent official TGSPDCL tariffs or final payable charges."

## 6. Exclusions and Assumptions

The current demonstration calculation does not include:

- Official application or service connection charges.
- Actual material and labour quotations.
- Government taxes or statutory charges.
- Actual electricity infrastructure survey results.
- GPS-based pole identification.
- Official TGSPDCL tariff integration.

These may be considered later if the project requirements and available information support them.

## 7. Approval and Change Management

The proposed rules must be reviewed before being treated as the team's agreed demonstration rules.

**Reviewer / Domain Expert:** [Name]

**Review Date:** [Date]

**Feedback:** [To be recorded]

**Changes Required:** [To be recorded]

**Approval Status:** Pending Review and Approval

**Approved Version:** [Version]

Any subsequent changes to the illustrative values or calculation formula must be documented and communicated to the development team.

## 8. Important Disclaimer

These rules are created solely for prototype demonstration and software testing. They must not be used to advise consumers about actual electricity connection costs or represented as official TGSPDCL pricing information.
