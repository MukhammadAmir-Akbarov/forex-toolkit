---
widgets: [broker-check]
verified: 2027-01-01
---

# Broker check

!!! abstract "What this tool does"
    It gives you buttons to the official warning lists and direct links to the
    registries of five regulators, shows historical licence data from the project
    reference, and helps you tick off red flags. You make the decision — the site
    approves nothing.

!!! danger "A beginner's most expensive mistake is not a bad trade"
    A bad trade costs one risk unit. A firm you cannot withdraw from costs the
    whole deposit. Verify the licence **before** your first deposit, not after
    your first withdrawal problem.

<div id="broker-check-widget"></div>

## First, the warning lists {#warning-lists}

Regulators publish the names of firms that work without permission or pretend to be
another company. It is the quickest check, so start here.

| List | Who is on it | How to search from the widget |
|---|---|---|
| [IOSCO I-SCAN](https://www.iosco.org/i-scan/) | warnings from regulators in different countries in one place | the name is filled in for you |
| [FCA Warning List](https://www.fca.org.uk/consumers/warning-list-unauthorised-firms) | firms without permission in the UK and clones of real ones | paste the name into the search |
| [CySEC](https://www.cysec.gov.cy/en-GB/investor-protection/non-approved-domains/) | websites with no Cyprus-licensed firm behind them | paste the website address into the search |
| [FSMA](https://www.fsma.be/en/warnings/companies-operating-unlawfully-in-belgium) | firms operating unlawfully in Belgium | the name is filled in for you |
| [CFTC RED List](https://www.cftc.gov/LearnAndProtect/Resources/Check/redlist.htm) | foreign firms that seek US clients without registration | the name is filled in for you |

Every EU country has its own regulator and its own list. ESMA, the EU-wide regulator,
[advises](https://www.esma.europa.eu/investor-corner/is-the-firm-regulated) looking for such firms on those regulators' websites and on the IOSCO portal.

!!! warning "Not on a list does not mean safe"
    - A new firm does not get listed at once, and scammers change names quickly.
    - Search different spellings of the name and the website address: IOSCO advises this too.
    - Found the name? Compare the website address. Clones of honest firms get listed as well.
    - After the lists, still check the licence in a registry.

**Uzbekistan.** We found no list of dishonest forex firms on the website of NAPP (the
National Agency of Perspective Projects): we looked on 1 January 2027. It does have registers of those who are allowed to work:
[securities market participants](https://napp.uz/en/pages/qimmatli-qog-ozlar-bozori-professional-ishtirokchilarining-reestri)
and [crypto providers](https://napp.uz/en/pages/erlsp). For forex licensing in the
country, see the [questions about the law](../uz/law-faq.md).

**Who sees the firm's name.** Nobody until you press a link. After that, only the
regulator whose website you opened.

## Why one licence is not enough

Large brokers usually operate several legal entities:

| Entity | For whom | Protection |
|---|---|---|
| EU / UK | clients in the EU and UK | strict: compensation funds, leverage caps |
| Offshore | often clients from our region | weak: disputes go under offshore law |

The broker's website may talk about the FCA while your account is opened with
the offshore company. So the real question is not "is there a licence at all"
but **"which legal entity holds my account"**.

## How to check a registry

1. Open the regulator link from the widget above.
2. Find the company by name — it must match the name in your contract, not the
   brand on the website.
3. Check the status: is the licence active or withdrawn?
4. Compare the address and licence number with the ones in the site footer.

If the company is not in the registry while the broker claims to be regulated,
that is your complete answer.

## Further reading

- [Scam protection](../uz/scam-protection.md) — how the schemes work and what to
  do if withdrawals have already stopped.
- [Brokers for Uzbekistan](../uz/brokers-uz.md) — what to weigh when choosing.
- [Withdrawing money](../uz/withdrawal-guide.md) — routes and fees.

The same tool is available in the terminal: `forex-broker-check "IC Markets"` or
`python tools/broker_check.py "IC Markets"`.

!!! warning "Not financial advice and not a broker rating"
    The project does not recommend particular brokers and receives no payment
    from them. Licence data are historical reference points and go out of date;
    the only source of truth is the regulator's official registry.
