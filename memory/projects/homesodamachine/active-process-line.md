---
name: active-process-line
description: "Derek's line for what stays on the build. The product, the install guides and the tools that make the product stay current; finished trials and studies live in Git; unused details inside active things go to him"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f2959116-8e91-41bf-b9fc-681c75790cf9
  modified: 2026-11-03T05:25:20.407Z
---

The build keeps current only what belongs to the active process of making the product:

- **Active (stays on the build):** the product itself (faucet, enclosure, every part that ships), the install guides, and the tools used to make the product: print preparers, the build and hsm. That includes what those tools depend on, such as the float sweep that `reservoir/prepare_print.py` requires.
- **Done (lives in the Git archive):** finished work, such as long-ago print trials and studies. Nothing needs it kept current, and it can be pulled back from Git. Deleting it is cheap.
- **Bring to Derek:** a detail inside an active thing that may not be used. Examples are a website panel like the /3d tube-shape modal, a render no page shows, or a check whose output no one reads. Sunk porting work is not a reason to keep one.

**Why:** Derek, 2026-11-02: "I don't want to keep anything we don't actively use. But I hope you understand the line a bit better now as far as the tools that we use to make this product are something that we actively use. The things that are this product, like the faucet and the enclosure, we actively use. And we use the install guides, but there might be details on the website, like that original tube modal was, that might not be actively used. And so that's the sort of stuff that I want you to bring to me. And as far as everything else, like a print trial that we did long ago, there's no reason that can't live in the Git archive. ... The point is, we shouldn't be wasting build time on something that doesn't need to be kept up to date constantly, that can be pulled out when we need it again, instead of being part of our active process." Earlier that day he said: "Fixtures we may print again. Trials will never be reprinted, we'll just make new trials instead."

**How to apply:** For each build step, ask whether it has to stay current for the active process. If it doesn't, it comes off the build, and a finished trial's folder can go to Git whole. Fixtures stay, because they may be printed again. Related: [[re-recommend-when-findings-change]], [[more-agents-goal]].
