![Bergonyx — Software development cooperative](./cover.png)

We build **AI agents, fintech infrastructure, travel platforms and smart contracts**. Our work starts with questions that affect customers directly. If a hotel supplier stops responding after a booking request, can the guest safely try again?

[Discuss a project](https://www.bergonyx.com/contact.html) · [How our cooperative works](https://www.bergonyx.com/cooperative.html)

## Engineering example

### [When should a travel agent ask for approval?](https://github.com/Bergonyx/Bergonyx/tree/main/examples/ai-agent-approval)

A guest approves a two-night stay for €248. The supplier returns a higher price. Can the agent proceed?

In this [runnable Python example](https://github.com/Bergonyx/Bergonyx/blob/main/examples/ai-agent-approval/approval.py), approval covers one hotel, one date range and one price. SQLite lets only one worker claim the approved proposal, even when two workers try at once. [Run the tests](https://github.com/Bergonyx/Bergonyx/blob/main/examples/ai-agent-approval/test_approval.py) to explore what happens when the quote changes or approval expires.

## Selected work

| Project | Engineering focus |
| --- | --- |
| [Homeunity Travel Club](https://www.bergonyx.com/work/travel-club.html) | Connecting travel suppliers and keeping booking status clear when a provider is slow to respond. |
| [Simply Exchange](https://www.bergonyx.com/work/simply-exchange.html) | Combining order books and automated market makers in a non-custodial trading platform. |
| [Homeunity · Digital asset rights](https://www.bergonyx.com/work/homeunity-rights.html) | Separating property ownership, cash flow participation and travel benefits in the registry and smart contracts. |
| [Simply Neobank](https://www.bergonyx.com/work/simply-neobank.html) | Designing account and payment workflows around banking partner integrations. |

## Engineering notes

- [When a booking times out](https://www.bergonyx.com/insights/when-a-booking-times-out.html) — how to handle an uncertain result before retrying.
- [The moment an assistant needs approval](https://www.bergonyx.com/insights/the-moment-an-assistant-needs-approval.html) — where to put human confirmation in an AI workflow.
- [What a token balance leaves out](https://www.bergonyx.com/insights/what-a-token-balance-leaves-out.html) — how to determine which rights a holder can exercise.

[Website](https://www.bergonyx.com/) · [Our cooperative](https://www.bergonyx.com/cooperative.html) · [Discuss a project](https://www.bergonyx.com/contact.html)

[LinkedIn](https://www.linkedin.com/showcase/bergonyx/) · [DEV Community](https://dev.to/bergonyx) · [Medium](https://medium.com/@bergonyx) · [X](https://x.com/bergonyx)
