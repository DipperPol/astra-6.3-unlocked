---
description: Price an option and its Greeks, or back out implied vol
argument-hint: S K T r sigma|price [call|put]
---
Use quantdesk.options on $ARGUMENTS: bs_price, bs_greeks, implied_vol if a price is given, binomial_crr for American. Check put-call parity. One-line verdict: rich, cheap or fair vs realized vol.
