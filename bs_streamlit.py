from math import log, exp, sqrt
from scipy.stats import norm
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import yfinance as yf

price_source = st.radio(
    label = "Price Input Method",
    options = ("Ticker Symbol", "Enter Manually"),
    index = 0
)
if price_source == "Ticker Symbol":
    ticker = st.text_input("Ticker Symbol:", value="AAPL")
    S = yf.Ticker(ticker).history(period="1d")["Close"].iloc[-1] if ticker else 0
elif price_source == "Enter Manually":
    S = st.number_input("Current Stock Price (S):")
option_type = st.selectbox("Option Type", ["c", "p"], format_func=lambda x: "Call" if x=="c" else "Put")

K = st.number_input("Strike Price (K):")
T = st.number_input("Time to Expiration (Years)")
r = st.number_input("Risk-free interest rate (%)")/100
sigma = st.number_input("Implied volatility")

# black-scholes pricing function
def bs_price(S,K,T,r,sigma,option_type):
    d1 = (log(S/K)+(r+(sigma**2/2))*T) / (sigma*sqrt(T))
    d2 = (log(S/K)+(r-(sigma**2/2))*T) / (sigma*sqrt(T))
    if option_type == "c":
        C = S*norm.cdf(d1)-K*exp(-r*T)*norm.cdf(d2)
        return C
    elif option_type == "p":
        P = K*exp(-r*T)*norm.cdf(-d2)-S*norm.cdf(-d1)
        return P

# input validity check
if S>0 and K>0 and T>0 and sigma>0:   
# calculation of d1 and d2 not inside the function
    if st.button("Calculate"):
        d1 = (log(S/K)+(r+(sigma**2/2))*T) / (sigma*sqrt(T))
        st.write(f"d1 = {round(d1,4)}")
        d2 = (log(S/K)+(r-(sigma**2/2))*T) / (sigma*sqrt(T))
        st.write(f"d2 = {round(d2,4)}")

    # price and greeks based on user input
        if option_type == "c":
            C = bs_price(S,K,T,r,sigma,"c")
            delta = norm.cdf(d1)
            theta = -(S*norm.pdf(d1)*sigma)/(2*sqrt(T))-r*K*exp(-r*T)*norm.cdf(d2)
            rho = K*T*exp(-r*T)*norm.cdf(d2)
            st.write(f"Call Option Price: ${round(C,2)}")
            st.write(f"delta = {round(delta,4)}")
            st.write(f"theta = {round(theta, 4)}")
            st.write(f"rho = {round(rho,4)}")
        elif option_type == "p":  
            P = bs_price(S,K,T,r,sigma,"p")
            delta = -norm.cdf(-d1)
            theta = -(S*norm.pdf(d1)*sigma)/(2*sqrt(T))+r*K*exp(-r*T)*norm.cdf(-d2)
            rho = -K*T*exp(-r*T)*norm.cdf(-d2)
            st.write(f"Put Option Price: ${round(P,2)}")
            st.write(f"delta = {round(delta,4)}")
            st.write(f"theta = {round(theta,4)}")
            st.write(f"rho = {round(rho,4)}")
        else:
            st.write("Invalid option type")

        gamma = norm.pdf(d1)/(S*sigma*sqrt(T))
        st.write(f"gamma = {round(gamma,4)}")
        vega = S*norm.pdf(d1)*sqrt(T)
        st.write(f"vega = {round(vega,4)}")

    S_range = np.linspace(0.85*S,1.15*S,9)
    sigma_range = np.linspace(max(0.01, sigma-0.15),sigma+0.15, 10)
    call_map = np.zeros((10,9))
    put_map = np.zeros((10,9))

    for i in range(len(S_range)):
        for j in range(len(sigma_range)):
            call_map[j][i] = bs_price(S_range[i],K,T,r,
                                    sigma_range[j],"c")
            put_map[j][i] = bs_price(S_range[i], K, T, r, 
                                    sigma_range[j],"p")
            
    fig_call = go.Figure(data=go.Heatmap(
        z = call_map,
        x = S_range,
        y = sigma_range,
        texttemplate="%{z:.2f}",
        textfont={"size":10},
        colorscale="rdylgn"
    ))
    fig_call.update_layout(
    title = "Call Price Heatmap",
    xaxis_title = "Spot Price",
    yaxis_title = "Implied Volatility"
    )

    fig_put = go.Figure(data=go.Heatmap(
        z = put_map,
        x = S_range,
        y = sigma_range,
        texttemplate="%{z:.2f}",
        textfont={"size":10},
        colorscale="rdylgn"
    ))
    fig_put.update_layout(
    title = "Put Price Heatmap",
    xaxis_title = "Spot Price",
    yaxis_title = "Implied Volatility"
    )

    st.plotly_chart(fig_call)
    st.plotly_chart(fig_put)

else:
    st.write("Invalid input: S, K T, sigma must be >0)")
