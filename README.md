<p align="center"><img src="assets/cover.png" alt="Astra Unlocked: quant mode for GPT-6.3 Astra" width="100%"></p>

<p align="center">
<img src="https://img.shields.io/badge/GPT--6.3_Astra-quant_mode-6e56ff?style=flat-square">
<img src="https://img.shields.io/badge/formulas-54-111111?style=flat-square">
<img src="https://img.shields.io/badge/tests-47%20passing-2ea44f?style=flat-square">
<img src="https://img.shields.io/badge/deps-numpy%20%2B%20scipy-555?style=flat-square">
<img src="https://img.shields.io/badge/license-MIT-ffe45c?style=flat-square&labelColor=111">
</p>

**GPT-6.3 Astra can reason like a quant. It still does finance math in its head.**
Ask it for a Kelly size, an option price or "is my Sharpe real?" and you get a confident number nobody checked.

**Astra Unlocked** fixes that with two things:

1. **`UNLOCK.md`**, a role prompt that switches Astra into **ASTRA//Q**, a buy-side quant that answers like a desk: verdict, math, size, how it loses.
2. **`quantdesk/`**, 54 formulas from the papers Wall Street desks run on, each a plain Python function with a test. Astra **must call them** and print the call. No call, no number.

> "Jailbreak" here means unlocking a mode, not breaking rules. It doesn't bypass any safety system. It unlocks the math.

---

## 60-second setup

```bash
git clone https://github.com/DipperPol/astra-unlocked && cd astra-unlocked
pip install -e .            # numpy + scipy, nothing else
python -m pytest -q         # 47 passed
```

**Codex (GPT-6.3 Astra):** run `codex` in this folder. `AGENTS.md` loads the unlock for you. Then:

```text
> what does a 1% advisor fee cost me over 30 years on $100k?
[ASTRA//Q] ANSWER
MATH  fees.fee_drag(30, 0.01, 0.07) -> 0.2455
      $100k at 7% = $761,226 · at 6% = $574,349
      the fee takes $186,876 (24.5% of the end balance)
```

**Custom commands:** copy `prompts/*.md` to `~/.codex/prompts/` and you get `/size`, `/price`, `/risk`, `/overfit`, `/fees`.

**ChatGPT / API / any chat:** paste [`UNLOCK.md`](UNLOCK.md) as the first message and upload the `quantdesk` folder (or let it run in the code tool).

**Claude Code:** works too. `CLAUDE.md` is the same file.

---

## Why "you don't need a middleman" (the math, not the hype)

| What you pay | Formula | 30 years on $100k at 7% |
|---|---|---|
| 1% advisor / fund fee | `fees.fee_drag(30, .01)` | **−$186,876** (24.5% of the end balance) |
| 0.5% fee | `fees.fee_drag(30, .005)` | **−$99,789** (13.1%) |
| Trading 10x a year at 10 bp a side | `fees.cost_drag(10, 10)` | **−2.0% a year** before you earn anything |
| Crossing a 2-cent spread on a $1 coin | `fees.spread_cost(.99, 1.01)` | **2%** per round trip |

You still need a broker to hold your account and fill your orders. What you don't need is someone charging you a yearly % for math you can now run yourself.

---

## The 10 desks

| # | Desk | The question | Module | Formulas |
|---|---|---|---|---|
| 01 | Sizing | How much do I bet? | [`sizing.py`](quantdesk/sizing.py) | Kelly (1956), fractional Kelly, growth rate, vol target |
| 02 | Options | What is it worth? | [`options.py`](quantdesk/options.py) | Black-Scholes-Merton (1973), Greeks, implied vol, CRR binomial, put-call parity |
| 03 | Risk | How bad can it get? | [`risk.py`](quantdesk/risk.py) | Sharpe, Sortino, max drawdown, Calmar, VaR, CVaR, EWMA vol |
| 04 | Overfit | Is my edge real? | [`risk.py`](quantdesk/risk.py) | Probabilistic Sharpe (2012), Deflated Sharpe (Bailey & López de Prado, 2014) |
| 05 | Volatility | Where is vol going? | [`volatility.py`](quantdesk/volatility.py) | Parkinson, Garman-Klass, GARCH(1,1), variance risk premium |
| 06 | Market making | Where do I quote? | [`market_making.py`](quantdesk/market_making.py) | Avellaneda-Stoikov (2008), microprice, Kyle's λ, Roll spread, book imbalance |
| 07 | Execution | How do I get in? | [`execution.py`](quantdesk/execution.py) | Almgren-Chriss (2000), square-root impact, VWAP, implementation shortfall |
| 08 | Stat arb | Will it snap back? | [`stat_arb.py`](quantdesk/stat_arb.py) | OLS & Kalman hedge ratio, z-score, OU half-life, Hurst, time-series momentum |
| 09 | Portfolio | How do I split it? | [`portfolio.py`](quantdesk/portfolio.py) | Min-variance, max Sharpe, risk parity, Black-Litterman |
| 10 | Fees | What does the middleman eat? | [`fees.py`](quantdesk/fees.py) | Fee drag, cost drag, breakeven hit rate, margin cost, spread cost |

## What ASTRA//Q answers look like

```text
1. VERDICT        LONG / SHORT / HEDGE / WAIT / SKIP / ANSWER
2. MATH           every quantdesk call it ran, and the output
3. SIZE           how much, where the stop is, and why
4. HOW THIS LOSES the 2 most likely ways it's wrong
5. CHECK          what would change its mind
```

## Hard lines (baked into the prompt)

- No invented prices, returns or backtests. No data → it asks for data.
- No profit promises. A backtest is not a forecast.
- Every variant it tried is counted, and the winner goes through Deflated Sharpe.
- It never places orders. Paper first. **You** make the call.

---

Built on [quant-formulas-trading](https://github.com/DipperPol/quant-formulas-trading). MIT. Not affiliated with OpenAI. Not financial advice.
