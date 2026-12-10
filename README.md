<div align="center">

<img src="./assets/identity-grid.svg" width="860" alt="Egbuchulam Chinedu Miracle — Founder Engineering Console" />

### `godleads1@github:~$ build --secure --useful --measurable`

**Technology Founder · Project Leader · Python Backend & AI Engineering**

I turn complex operational problems into secure, practical digital products—connecting business strategy, project delivery, data infrastructure, backend engineering and applied AI.

[LinkedIn](https://www.linkedin.com/in/egbuchulamchinedu/) · [Vsured](https://vsured.com/) · [Email](mailto:egbuchulamchinedu9@gmail.com) · [Xspeeria](https://xspeeria.com/) · [banda](https://bandaessentials.com/) · [Yemsays Properties](https://yemsaysproperties.com/) · [Softnationhomes](https://softnationhomes.com/) · [Haus of Zyzy](https://hausofzyzy.com/)

</div>

---

### `./current-mission`

- Building secure, trustworthy systems across **enterprise AI, fintech, business services and access technology**
- Learning and applying **Python backend engineering** and **AI engineering**, studying Python OOP end to end on a live production codebase
- Working with **FastAPI, Django, PostgreSQL, pgvector, Alembic, Git/GitHub and automated testing**
- Growing from project leadership into a hands-on **technical founder-operator**
- Focused on evidence: working software, tests, secure configuration and measurable outcomes

### `./venture-map --status=building`

| Initiative | Mission | My focus |
|---|---|---|
| **Dataplegma** | Secure enterprise data infrastructure and proactive intelligence | Data strategy · autonomous AI · trusted systems |
| **VSURED** | Visitor management and AI-assisted customer support | Product leadership · backend delivery · security |
| **Xspeeria** | Cross-border FX infrastructure for licensed partner banks, starting with Nigeria ⇄ UK / US / Canada | Strategy · product · backend design · governance |
| **banda (B & A Essentials)** | Human-delivered business support platform for founders in Nigeria and abroad | Full-stack build · payments · access control · ops |
| **KingdomCare** | Secure multi-church community-management platform | Platform vision · multi-tenant design · delivery |
| **Shepherd Connect** | Children's check-in for churches, with WhatsApp notifications to parents | Build · deployment · multi-church rollout |
| **Launch-Ready** | A Python-first kit for building, paying, securing and shipping apps in Nigeria | Curriculum · PDFs · video lessons *(planned)* |

> These initiatives are at different stages of development. I document what is built, what is being tested and what remains planned.

### `./pipeline --watch`

<img src="./assets/pipeline.svg" width="860" alt="Pipeline showing each initiative's stage: banda in pilot; Haus of Zyzy and Shepherd Connect live; Xspeeria, VSURED, Dataplegma and KingdomCare in build; Launch-Ready in planning" />

### `./ship-log --env=production`

| Status | Project | What shipped |
|---|---|---|
| 🟢 Live · pilot | [**banda**](https://bandaessentials.com/) | Django platform on a Hostinger VPS behind Cloudflare; plan-gated services; Paystack + Flutterwave (both business-verified); founders pilot opened Dec 2026 |
| 🟢 Live | [**Haus of Zyzy**](https://hausofzyzy.com/) | Custom WordPress theme + WooCommerce for a ready-to-wear fashion brand; Paystack for naira, Flutterwave for dollars |
| 🟢 In use | **Shepherd Connect** | Church check-in app with a WhatsApp bot; GitHub → Replit deploy flow; second church onboarding |
| 🟡 Building | **Xspeeria mobile** | Expo Router + TypeScript app built to the Figma spec; FastAPI backend designed with a 16-phase roadmap |
| 🟢 Live | **Client web builds** | VSURED, ClassicPro Laundry, AERA residents' association, Solicitors House, a Dataplegma founder portfolio and more — WordPress/Elementor and hand-built HTML |

### `./case-study xspeeria --custody=none`

<img src="./assets/escrow-flow.svg" width="860" alt="Animated diagram: two users match on Xspeeria, both fund a licensed partner bank's escrow, add their own payout accounts, and the bank pays each side. Xspeeria holds no money." />

<details>
<summary><b>Read the engineering notes</b> — money-safe backend design for a regulated FX product</summary>

<br>

- **No money held by the platform** — trades settle through partner-bank escrow; payouts go straight from escrow to each user's own accounts
- **Decimal-only money** with **round-half-to-even**, and a **transaction state machine** with timed windows (5-minute funding, 30-minute payout selection)
- **Partial fills**: one request can be matched against several offers, each trade tracked on its own
- **KYC per country** via Didit — ID, liveness, face match, sanctions/PEP and age checks; one verified account per person
- **Payout account numbers encrypted at rest**, only the last four digits ever shown
- **Corridors as switches**: a Super Admin turns currencies on or off; legally uncleared corridors stay locked in code as well
- **Compliance-driven architecture** — data-localisation rules shaped hosting (AWS, Lagos), and regulatory changes moved the model to *technology provider for licensed banks*
- Governance & compliance document suite generated programmatically from shared Node.js libraries

</details>

<details>
<summary><b><code>./case-study banda</code></b> — access control and trust in a service platform</summary>

<br>

- **Plan-based authorization**: Starter, Growth and Dedicated tiers; locked services are visible with an upgrade path, never reachable
- **Staff security**: authenticator-app 2FA (no SMS/email codes), invitation links that expire in 30 minutes, protected super-admin accounts
- **Client–staff chat anonymity** so work stays on-platform, with full super-admin audit access
- **Region-aware pricing**: naira plans for Africa, USD plans for international clients, live-rate conversion and pass-through third-party fees
- **Pay-before-access onboarding**, no silent auto-renewals, reminder 3 days before expiry and a 5-business-day grace period
- **Multi-channel notifications** (in-app, email, SMS, WhatsApp) when a request needs client input
- Terms, Privacy, Cookies and incident-response plan put through legal review before launch

</details>

### `neofetch --user=godleads1`

```text
   ██████╗   ██╗      godleads1@lagos-ng
  ██╔════╝  ███║      ─────────────────────────────────────────────
  ██║  ███╗ ╚██║      Role ....... Founder · Project Leader · Backend & AI
  ██║   ██║  ██║      Kernel ..... Python 3 · OOP, levelling up daily
  ╚██████╔╝  ██║      Backend .... FastAPI · Django · SQLAlchemy · Alembic
   ╚═════╝   ╚═╝      Data ....... PostgreSQL · pgvector · MySQL · pipelines
                      AI ......... RAG · embeddings · agents · Claude Code
                      Front ...... Expo Router · React · TypeScript · WordPress
                      Payments ... Paystack · Flutterwave · escrow design
                      Identity ... Didit KYC · TOTP 2FA · plan-based access
                      Messaging .. Resend · WhatsApp bots · Twilio
                      Ship ....... Git · Actions · pytest · VPS · Cloudflare · AWS
                      Lead ....... strategy · delivery · governance · partners
                      Fuel ....... coffee · faith · failing tests (briefly)
```

### `./engineering-principles`

```python
principles = {
    "security": "designed in, tested, and evidenced",
    "delivery": "small milestones with clear acceptance criteria",
    "data": "trusted, governed, and controlled by its owner",
    "money": "Decimal only, never floats; every state change is explicit",
    "ai": "grounded, auditable, and connected to real outcomes",
    "code": "think first, keep it simple, change only what the task needs",
    "growth": "learn deeply, build honestly, improve continuously",
}
```

### `./changelog --since=2026-10`

```diff
+ 2026-12  banda founders pilot opened · Paystack & Flutterwave verified
+ 2026-12  Xspeeria repositioned as technology provider to licensed dealer banks
+ 2026-12  Haus of Zyzy live with dual-currency checkout
+ 2026-11  banda deployed: Django on VPS, Cloudflare DNS, legal pages reviewed
+ 2026-11  Xspeeria corridors expanded: UK, US, Canada, EUR + 11 African markets (feature-flagged)
+ 2026-11  Shepherd Connect rolling out to a second church
+ 2026-10  Xspeeria mobile app started: Expo Router + TypeScript, built to Figma
```

<details>
<summary><code>$ history | tail -8</code> &nbsp;🥚</summary>

```bash
git commit -m "money is Decimal. never float. never again."
pytest -q                          # green. screenshot. send to the group chat.
grep -rn "TODO: security" .        # zero results is the only acceptable answer
python -c "import this"            # simple is better than complex — re-reading, again
deploy --env=staging && sleep 1 && echo "now break it on purpose"
cat terms-of-service.md | lawyer --review
git push origin main               # on a Friday? no.
echo "build honestly" >> ~/.plan
```

</details>

### `./contributions --source=github`

<img src="./assets/contributions.svg" width="860" alt="Godleads1 contribution activity for the last 53 weeks" />

<sub>Generated inside this repository from GitHub's public contribution calendar. No personal access token or third-party statistics service is used.</sub>

---

<div align="center">

**Open to conversations about backend engineering, solutions engineering, applied AI, fintech infrastructure, secure digital products and technical project delivery.**

`Lagos, Nigeria · building systems that earn trust`

</div>
