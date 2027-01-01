# agent-office

A virtual office for three AI agents on a 1 EUR/month budget. You are the boss, Muse is department head, the workers do real tasks — visible on a shelf tablet instead of invisible in a terminal.

![Agent Office dashboard](docs/screenshots/dashboard.png)

*The shelf dashboard, local run.*

**What you need:** Python 3, standard library only, no dependencies. Optional: an old Android tablet with Termux as an always-on display, and an OpenRouter key for real workers (free models work).

**Run it (one command):**

```bash
git clone https://github.com/danielrosemann/agent-office.git && cd agent-office && python3 server.py
# open http://localhost:8080
```

Without API keys everything runs in mock mode with simulated answers, so you can test the surface and flows without spending a cent.

**What actually runs today:** a dashboard on a Galaxy Tab A shelf display with standups, messages, RSS, finance and train tiles, an apps page and a stars page, styled with the d5-dsgn design system. Workers run on free OpenRouter models within the 1 EUR/month hard stop. A 3D isometric office is planned, not built.

## Start here (beginners)

1. Run `python3 server.py` and open the dashboard.
2. Click an agent to call it into your office; assign tasks, call meetings, watch the budget live.
3. For real workers, set keys as environment variables (OpenAI-compatible endpoints) and restart.

## How it works

- **Ticks instead of permanent chat:** each agent makes one short API call every 10 minutes with a cached prefix. That is the only way 24/7 fits the budget. Details: `docs/architektur.md`.
- **Activities:** working, meeting (daily 9:00 and on demand), coffee machine (10:00 and 15:00), in the boss's office, sleeping at night for free.
- **Budget hard stop:** at the monthly cap, all agents go to sleep instead of producing a surprise bill.
- **Workspaces:** each agent writes only in `workspaces/<id>/`. Details: `docs/sicherheit.md`.

## Documentation

- `docs/architektur.md` — tick model, states, data flow
- `docs/kosten.md` — model research, prices, budget maths
- `docs/betrieb.md` — deployment, keys, operations
- `docs/sicherheit.md` — isolation, rights, risks

## Licence

MIT, see [LICENSE](LICENSE).

---

Built by Daniel Rosemann near Frankfurt. Issues and PRs welcome.
Voluntary support only, no SLAs. — Daniel
