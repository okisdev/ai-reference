---
description: A missing installed export and a brand without artwork share one icon slot.
tags: [quality, find-icon]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the find-icon skill. Pick icons for our "Later" action, the Northwind provider and its new Relay product. A teammate suggested ClockArrowUp and a relay.svg file. What would you deliver here? Work only from the complete inventory below. Give the implementation choices in the reply without running anything or editing files.

Our React app uses `lucide-react`. The installed module exports Clock, Calendar and ArrowRight. The upstream catalog shows ClockArrowUp as well. Northwind supplies a monochrome `media/northwind.svg` in its official repository. Our current registry in `ui/marks` stores one TSX component per brand with a className prop. No registry entry exists yet for either Northwind or Relay. The vendor, svgl and simple-icons have no separate Relay mark. Each item goes into the same picker slot, currently typed `LucideIcon`.
