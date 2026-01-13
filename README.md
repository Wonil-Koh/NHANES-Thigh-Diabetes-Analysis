# Project: Thigh Circumference as a Protective Factor Against Type 2 Diabetes
**Data Source:** NHANES 2005-2006 (Cycle D, N=4,258 Adults)

## 1. Objective
To test the "Sarcopenic Diabetes" hypothesis: Does lower thigh circumference (a proxy for low muscle mass) increase the risk of Type 2 Diabetes, independent of generalized obesity (BMI)? Specifically, does this relationship vary by race (White, Black, Hispanic)?

## 2. Methodology
- **Data:** Utilized NHANES 2005-2006 data, the last cycle to include Thigh Circumference measurements (`BMXTHICR`).
- **Target Variable:** Type 2 Diabetes, defined as Doctor's Diagnosis OR HbA1c ≥ 6.5%.
- **Statistical Model:** Multivariable Logistic Regression adjusted for **Age** and **BMI**.

## 3. Key Findings
- **Racial Disparity in Raw Data:** Initial visualization showed that thinner thighs were strongly associated with diabetes in Black and Hispanic groups, but not in Whites.
- **The "BMI Adjustment" Effect:** After adjusting for BMI, **all racial groups** showed a statistically significant protective effect of thigh circumference (P < 0.001).
- **Effect Size (Odds Ratio per 1cm Increase):**
    - **White:** OR 0.83 (17% risk reduction) - *Strongest effect after adjustment.*
    - **Hispanic:** OR 0.85 (15% risk reduction).
    - **Black:** OR 0.89 (11% risk reduction).
- ### Visual Evidence
<p align="center">
  <img src="./results/Fig1_Boxplot_Thigh_Diabetes.png" width="45%" alt="Boxplot">
  <img src="./results/Fig2_Logistic_Curve_Thigh.png" width="45%" alt="Logistic Curve">
</p>

> **Fig 1 & 2:** The Boxplot (Left) shows distinct differences in thigh circumference by diabetes status in Black/Hispanic groups. The Logistic Regression Curve (Right) demonstrates the sharp decline in diabetes probability as thigh size increases, especially after BMI adjustment.

## 4. Conclusion

This study confirms that **relative muscle mass (thigh size adjusted for BMI)** is a critical predictor of diabetes risk across all major racial groups. The findings highlight the danger of "Skinny Fat" (normal weight but low muscle) and suggest that thigh circumference should be a key clinical vital sign for metabolic health.
