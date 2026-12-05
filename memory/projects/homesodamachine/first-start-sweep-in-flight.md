---
name: first-start-sweep-in-flight
description: "The first-start CO2 sweep and the move that brings it back (Derek, 2026-11-12): what the repo does not say — the limits of what the board can know about a drain, the open points left with Derek, and who held which part"
metadata:
  node_type: memory
  type: project
  originSessionId: 5d8449d8-5866-4c77-9601-4a58645ffeba
  modified: 2026-11-12T18:58:40.866Z
---

Derek asked for the sweep on 2026-11-12 ("2.5% sounds pretty expensive, but it sounds like it is pretty much necessary, so let's do it, and let's try to find a way to do it that requires the least effort and most pleasant experience for the human."), and later that day for the drain case: "it should be some sort of "welcome after drain" right? like the lever hold and the welcome already happen at the same time, same sequence of events of "getting started" right? And we get started again. I expect you and your peers to think through all of this and implement it correctly."

The repo records what was built (`firmware/lib/machine_policy/sweep_policy.h`, `move_policy.h`, the refill, sweep and move paragraphs in `firmware/src_appliance/README.md`, acceptance steps 3 and 13, the booklet). What follows is only what the repo does not say.

**The fact every design here runs into.** The carbonator's two reeds read closed only while the float is in their windows. Below the low reed both read open, exactly as between the two, so nothing on the board says "empty", and the faucet works with the plug out. A drain made unpowered is invisible until water has been pumped. That is why the move is something the person tells the machine first (the unplug is the commit), and why a start that finds the high reed open just asks for water instead of welcoming: knowing the tank was empty would mean pumping first and then dumping that water for the sweep. Derek said to look into a reed for that; what I found, and why it waits on a measurement, is in [[carbonator-reed-bands]].

**Open with Derek when I stopped (2026-11-12).**
- After the booklet's own page-31 relief (unplug, then drain at the lever) the machine now refills by itself, with no welcome and no sweep. I judged that right because the tank stays coupled and holds CO2; he has not said.
- Flavors during a move: the move leaves the reservoirs alone and the screens say to keep the machine upright. Nothing in the repo says a full reservoir may be tilted, and a customer has no Dry cycle.
- He never said whether the faucet strip's and booklet's words are right. Digital owner relayed that he wants firmware published as it lands and screens shown as they are.

**Mine and provisional, never run on gas.** The sweep's target, its time bound, the quiet that counts as the lever let go. Whether the DIGITEN meter counts gas at all is unknown until a carbonator is wet; Skip on the welcome is the way out if it does not. The start-up water ask is gated on a flash fact (a real refill has ended at the high reed) so bench boards and the prototype never pump at boot.

**Lesson from two bugs peers caught.** Gas on the meter means the lever is down, so the meter is not the pour's until it has gone quiet: any new way of ending a sweep has to wait for that (skip 0a6624441, forget e10af7126).

**Who held what.** Digital owner (bench, publishing, History) ended its session mid-day and is no longer reachable. Welcome screen build took the machine display's welcome and move screens, the phone app's notices, the booklet's page 30 and the bench; I held the main board, the faucet strip, the protocol and the factory pages. Publishing builds the working tree, so whoever publishes needs the tree's firmware clean, and we took turns by message.

Related: [[mccanns-tank-evaluation]], [[bench-console-sessions]].

Index line before its 2026-11-13 trim: Derek's 2026-11-12 CO2 sweep and the move that brings it back; no reed says "empty", so an unplugged drain is invisible to the board; open points left with him (silent refill after the page-31 relief, flavors upright, the words); numbers no gas has tested
