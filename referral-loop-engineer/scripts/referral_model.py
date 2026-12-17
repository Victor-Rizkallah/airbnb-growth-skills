#!/usr/bin/env python3
"""Referral programme model: funnel -> real cost per customer -> reward ceiling.

Standard library only. It answers four questions a dashboard will not:
  1. What does a referred customer really cost once fraud and "would have
     joined anyway" are taken out?
  2. How incremental does the programme have to be to beat paid acquisition?
  3. What is the largest reward the unit economics can carry?
  4. How much extra volume would a bigger reward have to produce to pay for itself?

Example (all rates are fractions: 0.015 means 1.5%)
-------
  python referral_model.py \
      --active-users 40000 --sender-rate 0.015 --invites-per-sender 3 \
      --invite-to-customer 0.05 \
      --referrer-reward 20 --referee-reward 20 \
      --first-order-margin 29 --ltv-margin 160 --paid-cac 70 \
      --incrementality 0.7 --fraud-rate 0.03 --currency EUR \
      --scenario "good,0.03,3.5,0.055" --scenario "better,0.05,4,0.06" --scenario "best,0.08,4.5,0.065"

If you know the middle of the funnel, give --click-rate, --signup-rate and
--purchase-rate instead of --invite-to-customer. Only their product affects
the economics; the split matters for deciding where to work.

One "cycle" is the period --active-users is measured over (normally a month).
"""
import argparse
import math
import sys


def frac(name, lo_open=True, hi=1.0):
    def check(v):
        x = float(v)
        if x > hi and x <= 100:
            raise argparse.ArgumentTypeError(f"{name} is a fraction: write {x / 100:g} for {x:g}%")
        if x > hi or x < 0 or (lo_open and x == 0):
            raise argparse.ArgumentTypeError(f"{name} must be {'above 0 and ' if lo_open else ''}at most {hi:g}")
        return x
    return check


def positive(name):
    def check(v):
        try:
            x = float(v)
        except ValueError:
            raise argparse.ArgumentTypeError(f"{name} must be a number")
        if not x > 0:
            raise argparse.ArgumentTypeError(f"{name} must be greater than zero")
        return x
    return check


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    f = ap.add_argument_group("funnel")
    f.add_argument("--active-users", type=positive("--active-users"), required=True,
                   help="Users eligible to refer in one cycle")
    f.add_argument("--sender-rate", type=frac("--sender-rate"), required=True,
                   help="Share of them who send at least one invite")
    f.add_argument("--invites-per-sender", type=positive("--invites-per-sender"), required=True)
    f.add_argument("--invite-to-customer", type=frac("--invite-to-customer"),
                   help="Invites -> new customers completing the qualifying action (use this OR the three below)")
    f.add_argument("--click-rate", type=frac("--click-rate"), help="Invites -> landing page visit")
    f.add_argument("--signup-rate", type=frac("--signup-rate"), help="Landing visit -> account created")
    f.add_argument("--purchase-rate", type=frac("--purchase-rate"), help="Account -> first qualifying action")
    f.add_argument("--scenario", action="append", default=[], metavar="LABEL,SENDER_RATE,INVITES,INVITE_TO_CUSTOMER",
                   help="A forecast to compare with the current funnel; repeatable")
    m = ap.add_argument_group("money")
    m.add_argument("--referrer-reward", type=float, default=0, help="Paid to the inviter per converted friend")
    m.add_argument("--referee-reward", type=float, default=0, help="Discount or credit the new customer receives")
    m.add_argument("--referrer-redemption", type=frac("--referrer-redemption"), default=1.0,
                   help="Share of referrer credit that costs you real margin. 1.0 if it is spent on things they "
                        "would have bought anyway (typical for subscriptions); lower if much of it expires unused")
    m.add_argument("--first-order-margin", type=float, help="Contribution margin on the first order, before rewards")
    m.add_argument("--ltv-margin", type=float, help="Lifetime contribution margin per customer, before rewards")
    m.add_argument("--paid-cac", type=float, help="Blended paid CAC, for comparison")
    m.add_argument("--paid-incrementality", type=frac("--paid-incrementality"), default=1.0,
                   help="Share of paid-attributed customers who are truly incremental (default 1.0, which flatters paid)")
    m.add_argument("--target-ratio", type=float, default=3.0, help="LTV:CAC you hold channels to (default 3)")
    m.add_argument("--currency", default="$", help="Symbol or code to print, e.g. EUR")
    r = ap.add_argument_group("reality adjustments")
    r.add_argument("--incrementality", type=frac("--incrementality"), default=1.0,
                   help="Share of referred customers who would NOT have joined anyway. Measure it; "
                        "the default 1.0 assumes none would have")
    r.add_argument("--fraud-rate", type=frac("--fraud-rate", lo_open=False, hi=0.99), default=0.0,
                   help="Share of rewarded conversions that are self-referrals or fakes")
    r.add_argument("--lifetime-cycles", type=float,
                   help="How many cycles a customer stays active; enables the lifetime viral factor")
    a = ap.parse_args()

    mids = [a.click_rate, a.signup_rate, a.purchase_rate]
    if a.invite_to_customer is None:
        if any(x is None for x in mids):
            ap.error("give --invite-to-customer, or all three of --click-rate --signup-rate --purchase-rate")
        i2c = a.click_rate * a.signup_rate * a.purchase_rate
        have_mid = True
    else:
        i2c = a.invite_to_customer
        have_mid = all(x is not None for x in mids)

    cur = a.currency
    sep = "" if len(cur) == 1 else " "

    def money(x):
        if x is None or math.isinf(x) or math.isnan(x):
            return "n/a"
        return f"{'-' if x < 0 else ''}{cur}{sep}{abs(x):,.2f}"

    keep = (1 - a.fraud_rate) * a.incrementality          # incremental customers per rewarded conversion
    R = a.referrer_reward * a.referrer_redemption + a.referee_reward  # cost per rewarded conversion

    def vol(sender_rate, invites, conv):
        senders = a.active_users * sender_rate
        inv = senders * invites
        cust = inv * conv
        return senders, inv, cust, cust * keep, cust * R

    senders, invites, cust, inc, payout = vol(a.sender_rate, a.invites_per_sender, i2c)

    print("# Referral programme model\n")
    print("## Funnel (current, one cycle)\n")
    print("| Step | Volume | Step rate |")
    print("|---|---|---|")
    print(f"| Eligible active users | {a.active_users:,.0f} | |")
    print(f"| Senders | {senders:,.0f} | {a.sender_rate:.2%} of actives |")
    print(f"| Invites sent | {invites:,.0f} | {a.invites_per_sender:.1f} per sender |")
    if have_mid:
        print(f"| Landing visits | {invites * a.click_rate:,.0f} | {a.click_rate:.1%} of invites |")
        print(f"| Signups | {invites * a.click_rate * a.signup_rate:,.0f} | {a.signup_rate:.1%} of visits |")
        print(f"| New customers | {cust:,.0f} | {a.purchase_rate:.1%} of signups |")
    else:
        print(f"| New customers | {cust:,.0f} | {i2c:.2%} of invites (middle of funnel not measured) |")
    print(f"| ...after fraud | {cust * (1 - a.fraud_rate):,.0f} | {1 - a.fraud_rate:.0%} legitimate |")
    print(f"| ...truly incremental | {inc:,.0f} | {a.incrementality:.0%} would not have come anyway |")
    if not have_mid:
        print("\nThe middle of the funnel is unmeasured. Instrument click, signup and qualifying action before "
              "optimising; until then you cannot tell a weak invite from a weak landing page.")

    print("\n## Loop strength\n")
    rate, rate_inc = cust / a.active_users, inc / a.active_users
    print(f"- New customers per active user per cycle: {rate:.4g} reported, **{rate_inc:.4g} incremental**")
    print(f"- That is one incremental customer per {1 / rate_inc:,.0f} active users per cycle." if rate_inc else "")
    if a.lifetime_cycles:
        k = rate_inc * a.lifetime_cycles
        print(f"- Lifetime viral factor (incremental customers each customer brings over {a.lifetime_cycles:g} "
              f"cycles): **K = {k:.3f}**")
        if k < 1:
            print(f"- Amplification: every 100 customers acquired elsewhere become about {100 / (1 - k):,.0f} "
                  "once referrals of referrals are counted. An amplifier on other acquisition, not an engine "
                  "by itself, which is the normal case.")
        else:
            print("- K at or above 1 would be self-sustaining growth. That is rare enough that the first thing "
                  "to do is re-check attribution for organic signups being counted as referred.")
    else:
        print("- Pass --lifetime-cycles to convert this into a lifetime viral factor. A per-cycle rate is not "
              "the K of the textbook formula and should not be reported as one.")

    print("\n## Unit economics\n")
    cac_true = R / keep
    print(f"- Reward cost per rewarded conversion: {money(R)}"
          + (f" (referrer {money(a.referrer_reward)} x {a.referrer_redemption:.0%} real cost + referee "
             f"{money(a.referee_reward)})" if a.referrer_redemption < 1 else ""))
    print(f"- Payout per cycle: {money(payout)}")
    print(f"- Cost per referred customer, as a dashboard shows it: {money(R)}")
    print(f"- **Cost per incremental customer: {money(cac_true)}** "
          f"(after {a.fraud_rate:.0%} fraud and {a.incrementality:.0%} incrementality)")
    paid_eff = None
    if a.paid_cac:
        paid_eff = a.paid_cac / a.paid_incrementality
        if a.paid_incrementality < 1:
            print(f"- Paid CAC per incremental customer: {money(paid_eff)} "
                  f"({money(a.paid_cac)} at {a.paid_incrementality:.0%} incrementality)")
        ratio = cac_true / paid_eff
        print(f"- Referral costs **{ratio:.2f}x** paid per incremental customer: "
              f"{'cheaper' if ratio < 1 else 'MORE EXPENSIVE'}."
              + ("" if a.paid_incrementality < 1 else " Caution: the paid figure is not adjusted for its own "
                 "incrementality, so this comparison favours paid. Pass --paid-incrementality if you know it."))
    if a.first_order_margin is not None:
        net = a.first_order_margin - R
        print(f"- First order after both rewards: {money(a.first_order_margin)} - {money(R)} = **{money(net)}** "
              "per rewarded conversion.", end=" ")
        if a.first_order_margin > 0:
            print(f"Rewards are covered after {R / a.first_order_margin:.1f} orders at that margin "
                  f"({cac_true / a.first_order_margin:.1f} once fraud and cannibalisation are counted). "
                  "Compare that with how many orders a referred customer actually places.")
        else:
            print()
    ceil_be = ceil_t = None
    if a.ltv_margin is not None:
        ceil_be = a.ltv_margin * keep
        ceil_t = ceil_be / a.target_ratio
        print(f"- Lifetime margin per rewarded conversion after fraud and cannibalisation: {money(ceil_be)}")
        print(f"- **Reward ceiling (both sides combined): {money(ceil_t)} for {a.target_ratio:g}:1, "
              f"{money(ceil_be)} to break even.** Current: {money(R)}.")
        if R > ceil_be:
            print("  - **ABOVE BREAK-EVEN. The programme loses money on every conversion at these assumptions.**")
        elif R > ceil_t:
            print(f"  - **Above the {a.target_ratio:g}:1 line** (currently {ceil_be / R:.1f}:1). Acceptable only if "
                  "you would accept that ratio from any other channel.")
        else:
            print(f"  - Within the ceiling ({ceil_be / R:.1f}:1)." if R else "")

    print("\n## How incremental does it have to be?\n")
    print(f"You are assuming {a.incrementality:.0%}. Everything above depends on it, so here is where the "
          "conclusions flip:\n")
    print("| For the programme to... | Incrementality must exceed | At your assumption |")
    print("|---|---|---|")
    legit = 1 - a.fraud_rate

    def row(label, need):
        if need is None:
            return
        if need > 1:
            print(f"| {label} | impossible at this reward ({need:.0%}) | fails |")
        else:
            print(f"| {label} | {need:.0%} | {'clears' if a.incrementality > need else 'FAILS'} |")
    if paid_eff:
        row("cost less than paid", R / (legit * paid_eff))
    if a.ltv_margin:
        row(f"reach {a.target_ratio:g}:1 LTV:CAC", a.target_ratio * R / (legit * a.ltv_margin))
        row("break even on lifetime value", R / (legit * a.ltv_margin))
    if not paid_eff and not a.ltv_margin:
        print("| (pass --paid-cac and --ltv-margin) | | |")
    if a.incrementality == 1.0:
        print("\n**Incrementality is at the default of 100%, which assumes nobody referred would ever have joined "
              "anyway. That is almost never true.** Re-run with a measured value or a deliberately low one.")

    if a.scenario:
        print("\n## Forecast scenarios\n")
        print("| Scenario | Sender rate | Invites/sender | Invite to customer | Reported customers | Incremental | Payout/cycle |")
        print("|---|---|---|---|---|---|---|")
        print(f"| current | {a.sender_rate:.2%} | {a.invites_per_sender:.1f} | {i2c:.2%} | {cust:,.0f} | {inc:,.0f} | {money(payout)} |")
        for s in a.scenario:
            try:
                label, sr, ips, c = [x.strip() for x in s.split(",")]
                sr, ips, c = float(sr), float(ips), float(c)
                if not (0 < sr <= 1 and 0 < c <= 1):
                    raise ValueError
            except ValueError:
                sys.exit(f'Bad --scenario "{s}". Expected "label,sender_rate,invites_per_sender,invite_to_customer" '
                         "with rates as fractions.")
            _, _, c_, i_, p_ = vol(sr, ips, c)
            print(f"| {label} | {sr:.2%} | {ips:.1f} | {c:.2%} | {c_:,.0f} | {i_:,.0f} | {money(p_)} |")
        print(f"\nCost per incremental customer is {money(cac_true)} in every row: funnel improvements change "
              "volume, not unit cost. Unit cost moves only with the reward, fraud and incrementality.")

    bench = paid_eff if paid_eff else (a.ltv_margin / a.target_ratio if a.ltv_margin else None)
    if bench and R > 0:
        bname = "paid CAC" if paid_eff else f"the {a.target_ratio:g}:1 ceiling"
        b_adj = bench * keep
        print("\n## Changing the reward: what volume change pays for it\n")
        print(f"A different reward is worth it only if the customers gained (or lost) cost less than {bname} "
              f"({money(bench)} per incremental customer). Holding fraud and incrementality constant:\n")
        print("| Combined reward | Change | Break-even volume change |")
        print("|---|---|---|")
        for mult in (0.5, 0.75, 1.25, 1.5, 2.0):
            r1 = R * mult
            if b_adj <= r1:
                be = "never pays at this reward" if mult > 1 else "n/a"
            else:
                L = (r1 - R) / (b_adj - r1)
                be = (f"needs at least {L:+.0%} volume" if mult > 1
                      else f"pays unless volume falls by more than {abs(L):.0%}")
            print(f"| {money(r1)} | {mult - 1:+.0%} | {be} |")
        print("\nA bigger reward usually raises fraud and lowers incrementality as well, so the real bar is "
              "higher than the table shows. Test reward size last.")

    todo = []
    if a.incrementality == 1.0:
        todo.append("incrementality: assumed, not measured (see the SKILL.md section on measuring it).")
    if a.fraud_rate == 0.0 and R > 0:
        todo.append("fraud rate is 0. Any cash-like reward attracts self-referral; estimate it from shared "
                    "devices, payment instruments and addresses.")
    if not have_mid:
        todo.append("click, signup and qualifying-action rates: unmeasured.")
    if todo:
        print("\n## Assumptions to replace with measurements\n")
        for t in todo:
            print(f"- {t}")


if __name__ == "__main__":
    main()
