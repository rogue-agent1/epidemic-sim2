#!/usr/bin/env python3
"""SIR and SEIR compartmental epidemic models."""
import sys

def sir(S0, I0, R0, beta, gamma, days):
    S, I, R = float(S0), float(I0), float(R0); N = S+I+R
    history = [(S,I,R)]
    for _ in range(days):
        dS = -beta*S*I/N; dI = beta*S*I/N - gamma*I; dR = gamma*I
        S += dS; I += dI; R += dR
        history.append((S,I,R))
    return history

def seir(S0, E0, I0, R0, beta, sigma, gamma, days):
    S, E, I, R = float(S0), float(E0), float(I0), float(R0); N = S+E+I+R
    history = [(S,E,I,R)]
    for _ in range(days):
        dS = -beta*S*I/N; dE = beta*S*I/N - sigma*E
        dI = sigma*E - gamma*I; dR = gamma*I
        S += dS; E += dE; I += dI; R += dR
        history.append((S,E,I,R))
    return history

def main():
    h = sir(999, 1, 0, beta=0.3, gamma=0.1, days=100)
    print("SIR Model (β=0.3, γ=0.1, N=1000):")
    for d in [0,10,20,30,50,100]:
        S,I,R = h[d]; print(f"  Day {d:3d}: S={S:.0f} I={I:.0f} R={R:.0f}")
    peak_day = max(range(101), key=lambda d: h[d][1])
    print(f"  Peak infections: day {peak_day}, I={h[peak_day][1]:.0f}")
    h2 = seir(999, 0, 1, 0, beta=0.5, sigma=0.2, gamma=0.1, days=150)
    print(f"SEIR peak: day {max(range(151), key=lambda d: h2[d][2])}")

if __name__ == "__main__": main()
