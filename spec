## Foreign Currency Hedging Model – Technical Specification

---

## Problem Statement

The firm expects to receive **€1,000,000 in 90 days**, creating exposure to fluctuations in the EUR/USD exchange rate. A depreciation of the euro relative to the U.S. dollar would reduce the USD value of the receivable, negatively impacting revenue and cash flow stability. The objective of this model is to evaluate hedging strategies that mitigate exchange rate risk and provide more predictable USD proceeds.

---

## Inputs (Known Variables)

| Named Range | Description                     | Value     | Unit     |
| ----------- | ------------------------------- | --------- | -------- |
| FC_AMT      | Foreign-currency receivable     | 1,000,000 | EUR      |
| S0_in       | Spot exchange rate at inception | 1.10      | USD/EUR  |
| F0_in       | Forward exchange rate           | 1.12      | USD/EUR  |
| R_USD       | U.S. interest rate              | 5%        | Annual % |
| R_FC        | Eurozone interest rate          | 3%        | Annual % |
| K_PUT       | Put option strike price         | 1.08      | USD/EUR  |
| K_CALL      | Call option strike price        | N/A       | USD/EUR  |
| PREM_PUT    | Put option premium              | 0.02      | USD      |
| PREM_CALL   | Call option premium             | N/A       | USD      |
| T_DAYS      | Time to settlement              | 90        | Days     |

**Data Sources:**
Rates are assumed based on current market conditions for instructional purposes.

---

## Assumptions & Constraints

* Interest rates are annualized using an **ACT/360 convention**
* No transaction costs, bid-ask spreads, or taxes are included
* Markets are assumed to be efficient (interest rate parity holds)
* Options are European-style and exercised only at maturity
* No credit or counterparty risk is considered
* The model assumes static hedging (no rebalancing before maturity)
* GBP-based template is used but interpreted as EUR for consistency

---

## Calculation Flow

### Forward Hedge

The firm enters a forward contract to sell €1,000,000 at the forward rate (F0_in).

USD proceeds are calculated as:

* Multiply FC_AMT by F0_in

This produces a fixed outcome:

* 1,000,000 × 1.12 = **$1,120,000**

---

### Money Market Hedge

The hedge is constructed through the following steps:

1. Borrow the present value of the foreign receivable:

   * Divide FC_AMT by (1 + R_FC × T_DAYS/360)

2. Convert borrowed euros to USD at the spot rate (S0_in)

3. Invest USD proceeds at the domestic interest rate:

   * Multiply USD amount by (1 + R_USD × T_DAYS/360)

At maturity, the euro receivable repays the loan. The resulting USD value should closely match the forward hedge due to interest rate parity.

---

### Option Hedge (Put Option)

The firm purchases a put option on the euro to establish a minimum exchange rate.

1. Premium Cost:

   * Multiply PREM_PUT by FC_AMT
   * Total premium = 0.02 × 1,000,000 = **$20,000**

2. Payoff Logic:

   * If S_T < K_PUT → exercise option and sell at K_PUT
   * If S_T ≥ K_PUT → sell at market rate (S_T)

3. Net USD Proceeds:

   * (Exchange rate used × FC_AMT) − premium cost

Minimum outcome:

* (1.08 − 0.02) × 1,000,000 = **$1,060,000**

This strategy provides downside protection with upside participation.

---

## Outputs

The model produces the following outputs:

* **Forward Hedge Result (USD):** Fixed USD proceeds

* **Money Market Hedge Result (USD):** Synthetic forward equivalent

* **Option Hedge Outcomes:** USD proceeds across different exchange rates

* **Unhedged Outcome:** Exposure to spot rate changes

* **Sensitivity Table: USD Proceeds by Strategy vs. S_T**

* **Chart: Hedging Strategy Comparison**

These outputs allow direct comparison of risk and return across strategies.

---

## Model Review — What Worked & What to Improve

### What Worked

* Forward hedge calculations produce a consistent locked-in value
* Money market hedge closely matches forward hedge, confirming parity
* Option hedge correctly captures asymmetric payoff structure
* Sensitivity analysis clearly shows risk exposure across scenarios

---

### Areas for Improvement

* Template labeling (GBP vs EUR) could be standardized for clarity
* Model could include both put and call strategies for completeness
* Greater use of named ranges would improve transparency and auditability
* Option pricing could be expanded to include volatility-based valuation
* Layout could be reorganized to separate inputs, calculations, and outputs more clearly

---

## Sensitivity Plan

The model evaluates exchange rate scenarios from **-5% to +5%** relative to the initial spot rate (1.10 USD/EUR).

* Range: 1.045 to 1.155
* Step size: 1% increments

For each scenario, the model calculates USD proceeds for:

* Unhedged position
* Forward hedge
* Money market hedge
* Option hedge

The resulting chart illustrates:

* Forward hedge as a flat line (no risk)
* Option hedge with a payoff floor and upside slope
* Unhedged position with full exposure

This analysis highlights trade-offs between risk protection and upside potential.

---

## Limitations & Next Steps

### Limitations

* Ignores transaction costs and liquidity constraints
* No consideration of credit or counterparty risk
* Assumes static hedging strategy
* Does not incorporate accounting or tax implications
* Option pricing is simplified and not based on market volatility

---

### Next Steps

This specification will be used to construct a structured AI prompt in Stage 4. The AI will replicate and enhance the model, evaluate hedging strategies under multiple scenarios, and generate a recommendation for the optimal hedging approach.

---

## Conclusion

The model provides a structured framework for evaluating foreign exchange risk and comparing hedging strategies. By quantifying trade-offs between certainty and flexibility, the analysis supports informed decision-making and improved financial risk management.
