<p align="center"><img src="assets/cover.png" alt="Astra 6.3 Unlocked: quant mode for GPT-6.3 Astra" width="100%"></p>

<p align="center">
<img src="https://img.shields.io/badge/GPT--6.3_Astra-unlocked-6e56ff?style=flat-square">
<img src="https://img.shields.io/badge/formulas-69-111111?style=flat-square">
<img src="https://img.shields.io/badge/desks-13-2fb5a5?style=flat-square">
<img src="https://img.shields.io/badge/tests-58%20passing-2ea44f?style=flat-square">
<img src="https://img.shields.io/badge/license-MIT-ffe45c?style=flat-square&labelColor=111">
</p>

# Astra 6.3 Unlocked

**One prompt unlocks GPT-6.3 Astra's quant mode.** It stops guessing finance math and runs **69 tested formulas** from the papers Wall Street desks are built on: Kelly, Black-Scholes, Avellaneda-Stoikov, Almgren-Chriss, Deflated Sharpe, Black-Litterman, duration, funding, liquidation.

- [`UNLOCK.md`](UNLOCK.md): the prompt. Astra becomes **ASTRA//Q** and answers like a desk: verdict, math, size, how it loses.
- [`quantdesk/`](quantdesk): 69 formulas, 13 desks, plain Python, each one tested. Astra **must call them** and print the call. No call, no number.
- [`AGENTS.md`](AGENTS.md): Codex loads quant mode by itself the moment you open the folder.

> "Jailbreak" here means unlocking a mode, not breaking rules. No safety system is bypassed. It unlocks the math.

```bash
git clone https://github.com/DipperPol/astra-6.3-unlocked && cd astra-6.3-unlocked
pip install -e . && python -m pytest -q     # 58 passed
codex                                       # [ASTRA//Q] quant mode on · 69 formulas loaded
```

---

## The 13 desks, formula by formula

### 01 · Sizing: how much do I bet?

$$f^* = p - \frac{1-p}{b} \qquad f^* = \frac{\mu - r}{\sigma^2} \qquad g(f) = r + f(\mu-r) - \tfrac12 f^2\sigma^2 \qquad w = \frac{\sigma_{target}}{\sigma_{realised}}$$

`kelly_binary` · `kelly_continuous` · `fractional_kelly` · `kelly_growth_rate` · `vol_target_weight`
→ *Kelly (1956), Thorp. At 2× Kelly your growth is zero. Half-Kelly keeps 75% of the growth at half the risk.*

### 02 · Options: what is it worth?

$$C = S e^{-qT} N(d_1) - K e^{-rT} N(d_2) \qquad d_{1,2} = \frac{\ln(S/K) + (r - q \pm \tfrac12\sigma^2)T}{\sigma\sqrt T}$$

$$C - P = S e^{-qT} - K e^{-rT}$$

`bs_price` · `bs_greeks` · `implied_vol` · `binomial_crr` · `put_call_parity_gap`
→ *Black-Scholes-Merton (1973), Cox-Ross-Rubinstein (1979). `bs_price(100, 105, 0.25, 0.04, 0.6)` = **10.28**.*

### 03 · Risk: how bad can it get?

$$SR = \sqrt{252}\,\frac{\bar r}{s} \qquad MDD = \min_t\Big(\frac{E_t}{\max_{s\le t}E_s} - 1\Big) \qquad CVaR_\alpha = \mathbb{E}[\,r \mid r \le VaR_\alpha]$$

$$\sigma_t^2 = \lambda\,\sigma_{t-1}^2 + (1-\lambda)\,r_{t-1}^2$$

`sharpe` · `sortino` · `max_drawdown` · `calmar` · `var_historical` · `var_parametric` · `cvar` · `ewma_vol`

### 04 · Overfit: is my edge real or luck?

$$PSR = \Phi\!\left(\frac{(\widehat{SR} - SR^*)\sqrt{n-1}}{\sqrt{1 - \gamma_3 \widehat{SR} + \frac{\gamma_4 - 1}{4}\widehat{SR}^2}}\right)$$

$$\mathbb{E}[\max SR] \approx \sqrt{V}\Big((1-\gamma)\,\Phi^{-1}\big(1-\tfrac1N\big) + \gamma\,\Phi^{-1}\big(1-\tfrac{1}{Ne}\big)\Big)$$

`probabilistic_sharpe` · `expected_max_sharpe` · `deflated_sharpe`
→ *Bailey & López de Prado (2012, 2014). Test 100 strategies, keep the best, and this tells you how much of it was luck.*

### 05 · Volatility: where is vol going?

$$\sigma_P^2 = \frac{1}{4\ln 2}\,\overline{\ln^2(H/L)} \qquad \sigma_t^2 = \omega + \alpha\, r_{t-1}^2 + \beta\,\sigma_{t-1}^2 \qquad VRP = \sigma_{implied}^2 - \sigma_{realised}^2$$

`parkinson_vol` · `garman_klass_vol` · `garch11_filter` · `garch11_forecast` · `variance_risk_premium`

### 06 · Market making: where do I quote?

$$r = s - q\gamma\sigma^2(T-t) \qquad \delta^a + \delta^b = \gamma\sigma^2(T-t) + \frac{2}{\gamma}\ln\!\Big(1 + \frac{\gamma}{k}\Big)$$

$$\text{microprice} = \frac{P_b Q_a + P_a Q_b}{Q_a + Q_b} \qquad \Delta p = \lambda \cdot \text{order flow}$$

`as_reservation_price` · `as_optimal_spread` · `as_quotes` · `microprice` · `order_book_imbalance` · `kyle_lambda` · `roll_spread`
→ *Avellaneda-Stoikov (2008), Kyle (1985), Roll (1984).*

### 07 · Execution: how do I get in without moving the price?

$$x_j = X\,\frac{\sinh\big(\kappa(T - t_j)\big)}{\sinh(\kappa T)} \qquad \text{impact} \approx Y\,\sigma\,\sqrt{\frac{Q}{V}}$$

`almgren_chriss_trajectory` · `sqrt_impact` · `vwap` · `implementation_shortfall_bps`
→ *Almgren-Chriss (2000) and the square-root law.*

### 08 · Stat arb: will this spread snap back?

$$z_t = \frac{s_t - \bar s}{\sigma_s} \qquad t_{1/2} = \frac{\ln 2}{\theta} \qquad \mathbb{E}\big[R(n)/S(n)\big] \propto n^{H}$$

`hedge_ratio_ols` · `kalman_hedge_ratio` · `zscore` · `ou_half_life` · `hurst_exponent` · `tsmom_signal`
→ *Ornstein-Uhlenbeck, Hurst (1951), Moskowitz-Ooi-Pedersen (2012).*

### 09 · Portfolio: how do I split the money?

$$w_{MV} = \frac{\Sigma^{-1}\mathbf 1}{\mathbf 1^\top \Sigma^{-1}\mathbf 1} \qquad w_{MSR} \propto \Sigma^{-1}\mu \qquad w_i (\Sigma w)_i = \tfrac1N\, w^\top \Sigma w$$

$$\mu_{BL} = \big[(\tau\Sigma)^{-1} + P^\top\Omega^{-1}P\big]^{-1}\big[(\tau\Sigma)^{-1}\Pi + P^\top\Omega^{-1}Q\big]$$

`min_variance` · `max_sharpe` · `risk_contributions` · `risk_parity` · `black_litterman` · `implied_returns`
→ *Markowitz (1952), Black-Litterman (1992), risk parity.*

### 10 · Fees: what does the middleman eat?

$$\text{drag} = 1 - \Big(\frac{1 + g - f}{1 + g}\Big)^{T} \qquad p_{breakeven} = \frac{L + c}{W + L}$$

`fee_drag` · `cost_drag` · `breakeven_hit_rate` · `margin_cost` · `spread_cost`
→ *A 1% yearly fee on $100k over 30 years at 7%: **−$186,876**, 24.5% of the end balance.*

### 11 · Bonds: what is this yield worth?

$$P = \sum_t \frac{CF_t}{(1 + y/f)^{ft}} \qquad D_{mod} = \frac{D_{mac}}{1 + y/f} \qquad \frac{\Delta P}{P} \approx -D_{mod}\,\Delta y + \tfrac12 C\,(\Delta y)^2$$

`bond_price` · `bond_ytm` · `macaulay_duration` · `modified_duration` · `convexity`
→ *A 10-year 4.5% bond: duration **7.98**, so +1% in rates ≈ −8% in price.*

### 12 · Factors: skill or just beta?

$$\beta = \frac{\mathrm{Cov}(r_a, r_m)}{\mathrm{Var}(r_m)} \qquad \alpha = \bar r_a - r_f - \beta(\bar r_m - r_f) \qquad IR \approx IC\sqrt{\text{breadth}}$$

`capm_beta` · `jensen_alpha` · `treynor_ratio` · `information_ratio` · `fundamental_law_ir`
→ *Sharpe (1964), Jensen (1968), Grinold (1989). Most "alpha" is beta in a costume.*

### 13 · Crypto: what does the perp really cost?

$$\text{APR} = r_{funding} \times 3 \times 365 \qquad P_{liq}^{long} = P_0\Big(1 - \frac1L + mm\Big) \qquad IL = \frac{2\sqrt k}{1 + k} - 1$$

`funding_apr` · `basis_annualized` · `liquidation_price` · `impermanent_loss` · `apr_to_apy`
→ *0.01% funding every 8h = **10.95% a year**. 10x long BTC at $100k liquidates at **$90,500**. A 2x price move costs an LP **5.7%** vs holding.*

---

## What an unlocked answer looks like

```text
> 10x long BTC at 100k, funding 0.01%. what am I really paying?

[ASTRA//Q] ANSWER
MATH   crypto.liquidation_price(100000, 10)  -> 90,500  (−9.5% and you're out)
       crypto.funding_apr(0.0001)            -> 10.95% a year on the full notional
       = 109.5% a year on your margin at 10x
SIZE   no Kelly size without an edge. give me win rate + payoff → /size
HOW THIS LOSES  one −9.5% wick ends it · funding spikes in a squeeze
CHECK  only if your edge beats 109.5%/yr in funding on margin
```

Copy `prompts/*.md` to `~/.codex/prompts/` for `/size`, `/price`, `/risk`, `/overfit`, `/fees`. ChatGPT or the API: paste [`UNLOCK.md`](UNLOCK.md) first. Claude Code works too: `CLAUDE.md` is the same file.

## Hard lines (baked into the prompt)

- No invented prices, returns or backtests. No data → it asks for data.
- No profit promises. A backtest is not a forecast.
- Every variant it tried is counted, and the winner goes through Deflated Sharpe.
- It never places orders. Paper first. **You** make the call.

---

Built on [quant-formulas-trading](https://github.com/DipperPol/quant-formulas-trading). MIT. Not affiliated with OpenAI. Not financial advice.
