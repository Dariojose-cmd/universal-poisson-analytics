# Universal Poisson Analytics Engine (Dixon-Coles)

An advanced, research-oriented implementation of the modified Poisson model (Dixon-Coles) designed for predictive sports analytics. This engine is architected to dynamically handle both long-term domestic leagues and short-horizon international tournaments (e.g., FIFA World Cup, Copa América).

## Project Overview
Standard Dixon-Coles implementations suffer from critical failures when applied to international tournaments due to:
1. **Network Sparsity:** National teams across different confederations rarely play each other, creating disconnected data graphs.
2. **Neutral Ground Bias:** Standard models assume absolute home advantage based on fixture formatting.
3. **Data Scarcity:** Low sample size per team per year compared to domestic clubs.

This framework aims to solve these limitations by implementing a hybrid regression approach using ELO/FIFA historical data as statistical priors, alongside dynamic post-regression overlays for live match-day variables (referee strictness and goalkeeper efficiency metrics).

## Current Architecture Status
- [x] Core data ingestion and weight decay pipelines.
- [x] Basic Dixon-Coles Log-Likelihood optimization scaffold.
- [ ] Implement ELO-prior regularization layer (In Progress - *Reason for Claude Max Grant application*).
- [ ] Match-day referee/goalkeeper overlay matrices.

## Tech Stack
- **Language:** Python 3.10+
- **Mathematical Frameworks:** Statsmodels, Scipy (Optimize), In-house Matrix Builders.
- **Data Manipulation:** Pandas, Numpy.    