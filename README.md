# Black-Scholes Option Pricing Model

   An interactive Streamlit dashboard for pricing European call and put options using the Black-Scholes model, with full Greeks computation and heat map visualisation.

   ## Features

   - Closed-form Black-Scholes pricing for European calls and puts
   - Computation of all five Greeks: Delta, Gamma, Theta, Vega, Rho
   - Interactive dual call/put price heat maps over spot price and implied volatility ranges
   - Live market data integration via yfinance for automated spot price retrieval
   - Input validation and reusable pricing functions

   ## Installation

```bash
   pip install -r requirements.txt
```

   ## Usage

```bash
   streamlit run bs_opm.py
```

   The dashboard will open in your browser. Choose between fetching a live price via ticker symbol or entering the spot price manually, then input strike, time to expiry, risk-free rate, and implied volatility to compute the option price and Greeks.

   ## Tech Stack

   Python, NumPy, SciPy, Streamlit, Plotly, yfinance

   ## Roadmap

   - CRR binomial tree pricing and convergence benchmark vs closed-form
   - Explicit finite difference scheme for the Black-Scholes PDE
   - Implied volatility surface visualisation
