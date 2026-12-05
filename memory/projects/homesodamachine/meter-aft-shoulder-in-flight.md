---
name: meter-aft-shoulder-in-flight
description: "Back-top's flow meter aft shoulder: the 2026-11-15 exchange behind its corbel, which two sessions read differently and Derek questioned on 2026-11-19; where the transcripts are; its support is unbuilt and unprinted"
metadata:
  node_type: memory
  type: project
  originSessionId: deca762e-cd6c-4176-87a0-953586e93e86
  modified: 2026-11-20T05:34:04.927Z
---

The spot is the aft end shoulder of the flow meter receiver on back-top. Ceiling-down, it prints over the Pisco receiver, with a slot between that receiver and the east flank. The Pisco's east wing-tip cavity opens into that slot.

**2026-11-15**, Claude session "Back top plate" (`e7dafbb7-fef5-43e7-b29c-95df224402cf.jsonl`). What was on Derek's screen, in order:
- line 421, his request for the three catch cavities no screwdriver reaches (one ASSE side, both Pisco sides): "I think we need to simply do a corbel and adjust our snap geometry to fit that corbel."
- lines 1111 and 1123, the agent on the meter's aft shoulder: "The corbel option is out", because a slope there "would hit the Pisco snap cap", and "my pick is now the designed breakaway support with a real trunk. It would stand in the narrow gap beside the Pisco and reach under the shoulder".
- line 1139, his reply: "You don't understand what makes the support not removable. What you suggest would not make for a removable support because I cannot put a screwdriver in a place that pries or pulls that tree in a direction that will also remove its interface layers from where they are (at least partially) fused with the first layer." and "Regarding not having room, I suspect the problem is that you did not try reducing wing length?"

The agent took that reply as a ruling on the meter shoulder. It built a corbel under the shoulder and cut the Pisco cover's east corner and leaf to clear it (e907b50c5).

Three hours later his handoff to Codex ("Prepare and start back top print", rollout `01a1e285-74f2-7ca1-ad35-088a1882fd49`) listed what he had asked for: "We have corbels where I asked for them on the pisco channels and asse channel". It names no meter corbel.

**His reply was about the Pisco's wing-tip cavity, not the meter.** The transcript alone does not show that. On 2026-11-19 I told him the reply had steered that agent to the meter corbel. He answered: "I'm not sure anyone has recovered this exchange correctly yet", and asked whether "what you suggest" was "a support for the flow meter or a support for wing tip rib reception cavity on the pisco". I then read it as the Pisco cavity, from the handoff list and his line-421 request, and listed what followed: he never asked for the meter's corbel, he never said a support under the meter's shoulder couldn't be reached, and what he objected to on both days is support in the Pisco's wing-tip cavity. His answer to that: "Yes. Precisely." The Nov 15 agent had applied a reply about the Pisco to the meter.

**2026-11-18**, Codex "Snaps" stretched the corbel along the whole receiver on its own (fa86afa26). The same day it opened the ceiling recess to the flank at his request, which widened the slot beside the Pisco receiver.

**2026-11-19**, Claude session "Codex agents handoff" (`cc1711b9-bcd0-434a-953d-ad9cc1f2fdbc.jsonl`), his words in order:
- on the failed corner print: "It's got an extra corbel under it that gets in the way of things."
- "Delete that corbel - and then tell me why it was added - and then tell me why you kept it." Deleted in 4c94a5d90.
- "What interferes with a tree there?"
- quoting "About 1 mm of its foot sits under the catch's overhang": "That is worth fixing. Please fix that in your implementation so I can actually post process (physically remove) this support that we need (that you are digitally adding)".

**State at 23:40 on 2026-11-19.** The committed source supports only the shoulder's open west edge, and that support's foot stands on the Pisco receiver's underside. Derek, to "Codex agents handoff" at 23:20: "no special avoidance of fitted surfaces is necessary". Since 16d933f02 the review's no-support zones are the catch pockets only, so that foot passes and a tree under a catch still counts. No print has tried any support at this shoulder.

A `Derek:` trailer carries his answer without the question it answered, and the question on his screen may not be the one he was answering. Related: [[tracing-provenance-in-transcripts]].
