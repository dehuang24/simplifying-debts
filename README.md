# Simplifying Debts: Smart Cash Flow Minimizer 💰

This project is a Python implementation of a **Cash Flow Minimization Algorithm**. It solves the common problem of settling complex debts within a group (e.g., friends splitting bills, roommates sharing expenses) by reducing the total number of transactions required to clear all balances.

## 🎯 Project Overview

In a group setting, people often borrow money from each other, creating a tangled web of debts (Graph). This tool calculates the **net balance** for each individual and uses a **Greedy Algorithm** to match debtors and creditors efficiently, minimizing the transaction count.

### 1. Data Structures & Logic
- **Graph Representation:** Modeled the debts as a directed graph where nodes represents individuals and edges represent the debt amount.
- **Net Balance Calculation:** - For each person, I calculated the `Net Amount = (Total Credit - Total Debit)`.
  - **Positive Net Amount:** The person should *receive* money (Creditor).
  - **Negative Net Amount:** The person should *pay* money (Debtor).
  - **Zero:** The person is settled.

### 2. Optimization Algorithm (Greedy Approach)
- The algorithm iteratively matches the person with the **highest debt** to the person with the **highest credit**.
- This ensures that large debts are settled first, significantly reducing the number of small, fragmented transactions.

