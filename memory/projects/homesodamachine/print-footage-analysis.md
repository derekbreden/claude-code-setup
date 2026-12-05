---
name: print-footage-analysis
description: "Reading a print-failure recording frame by frame — where the full-rate segment is, why frames must be registered on the bed, and how a frame gets tied to its G-code move"
metadata:
  node_type: memory
  type: reference
  originSessionId: 90bde253-5be5-466d-b433-37b51a346278
  modified: 2026-11-12T07:08:18.155Z
---

Found out on 2026-11-11/12 working the white faucet-tip failure on Mark1 (`hardware/printed-parts/faucet/sculpted/prints/2026-11-11-white-tip-scan-mark1`).

- The iCloud archive (`Bambu-recordings/Mark1`) keeps one frame per second. The full-rate segment (30 fps, 1680 wide, about 250 MB) stays on the printer under `/ipcam`. It comes off over FTPS the way `tools/hsm/printer-tools/src/ftp.rs` does it: host and code from `~/.config/h2c-gc/run.sh`, curl config on stdin. The sidecar JSON's `source.sha256` checks the download.
- On the H2C the bed moves in Z, so every hop and every layer change shifts the whole print in the image, about 5.5 px per mm at that camera. Phase correlation on the bed texture registers two frames, and the shift it returns is the Z of that frame.
- The toolhead's logo plate tracks well by template match. Two frames with the head in the same place one layer apart, registered on the bed and alternated, are what Derek means by toggling; shadows and occlusion cancel in that pair and do not in patch tracking near the nozzle.
- A trapezoid-acceleration simulation of the plate G-code, aligned to the tracked head (subsequence DTW on X−Y, then one time offset per layer), names the layer and the move behind each frame to within a frame or two. Below the height where the slicer merges them, support layers and model layers alternate, so one repeat in the video is two G-code layers.
- For a nonplanar job, the nozzle tip height against the tops of earlier tracks under its flat, split into older layers and the same layer, shows where the toolpath itself commands contact.
- A phone close-up of a mirror-symmetric part cannot be read for left and right by eye: on this tip I took the crown of the inside edge for a diagonal and placed a mark on the wrong side for two replies. Fitting the layer's sliced outline onto a photo that shows the whole top (homography from the outer rim and the prong corners, `scipy.optimize.least_squares`) settles it; landmarks then carry the answer to the close-ups.
- No system Python has numpy or OpenCV; a Homebrew `python3 -m venv` with pip numpy, opencv-python-headless and matplotlib installs cleanly.

The scripts for this lived in the session scratchpad, which a reboot empties ([[scratchpad-wiped-on-reboot]]); none of them is in the repo.

Index line before its 2026-11-13 trim: full-rate camera segments stay on the printer under /ipcam; register frames on the bed; align a G-code simulation to the tracked head to name each frame's move (2026-11-12)
