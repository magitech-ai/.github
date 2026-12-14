<p align="center">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="../brand/collateral/readme-banner-dark.svg"
    />
    <source
      media="(prefers-color-scheme: light)"
      srcset="../brand/collateral/readme-banner-light.svg"
    />
    <img
      alt="Magitech"
      src="../brand/collateral/readme-banner-light.svg"
      width="100%"
    />
  </picture>
</p>

# Magitech

Magitech is a technology company building for a world where people work
alongside autonomous systems.

We build the products, services and infrastructure that turn work—turning powerful
AI into useful, dependable tools and experiences.

## What we're building: the self-governing software ecosystem

Most production code is already written by AI agents. The open question —
the one Magitech exists to answer — is whether software that no human
writes line-by-line can be *more* trustworthy than software humans wrote
by hand. Our thesis: yes, but only if the medium itself changes. Safety
cannot live in convention, review, or hope; it has to live in semantics.

So we are building a **self-governing software ecosystem**: software
written, run, verified, and evolved entirely by AI agents, inside a
constitution of capabilities and contracts that makes whole classes of
failure impossible. Humans move up permanently — from writing code to
writing the laws code must obey — while agents generate and evolve
everything inside those laws, under gates, with every capability granted
explicitly and every change reversible and attributable.

The layers, as they exist today:

- **[Mica](https://github.com/magitech-ai/mica)** — an agent-native
  programming language: safety and security as first-class semantics,
  capability effects verified by the checker and re-gated at runtime,
  contracts that execute, and a JSON protocol (`describe`, diagnostic
  codes, interface hashes) built for the reader that actually writes
  most code today: a model with tools.
- **[Animas](https://github.com/magitech-ai/animas)** — the composable
  micro-kernel: everything is a component, effects unwind in LIFO order
  on unload, and waterfall middleware can inspect, transform, or veto
  behaviour. The physics of a world where change is cheap and undoable.
- **[Magimoire](https://github.com/magitech-ai/magimoire)** — the host
  runtime where agents live and work, with the component ecosystem
  ([Magirunes](https://github.com/magitech-ai/magirunes)) and human-facing
  surfaces on top ([Magiplace](https://github.com/magitech-ai/magiplace)).
- **[home-swe-home](https://github.com/magitech-ai/home-swe-home)** — the
  lights-out software factory: goals in, verified software out, nobody
  watching the floor.

Winning looks like a production system written entirely by agents —
including improvements to its own toolchain — running unattended for a
year, read line-by-line by no human, with a complete safety case a human
can verify in an afternoon. Mica is the wedge that proves the first claim
at language scale; the rest of the ecosystem is where the claim gets
tested for real.

> “Any sufficiently advanced technology is indistinguishable from magic.”
> — Arthur C. Clarke, *Profiles of the Future: An Inquiry into the Limits of
> the Possible* (1962), Clarke’s Third Law
