# PSAXDE · Into the Vortex

[Watch the demo](https://psaxde.github.io/c64-vortex/) · [Play Vortex Run](https://psaxde.github.io/c64-vortex/game.html)

A PAL Commodore 64 onefile demo and a companion arcade game. Both browser pages are self-contained and include a downloadable PRG. Tap **Ton an** for sound.

## Demo

The 6,144-frame loop lasts 122.88 seconds at 50 Hz. Twelve sections combine a chrome logo, six moving colour fields, two rotating solids in different palettes, hardware sprites and a scrolling message. The builder projects the 3D meshes into scanline spans. The 6510 paints those spans in screen RAM and plays three SID voices from a 768-step score.

## Vortex Run

Use left and right to change lanes. Collect 16 cyan diamonds and avoid the red mines. Three hits end the run. Speed increases after six and twelve crystals. Press Space, Start or joystick fire to play again.

## Running on a C64

Load either [psaxde.prg](psaxde.prg) or [vortex-run.prg](vortex-run.prg) at its stored address on a PAL C64 and type RUN. Use joystick port 2 for the game.

The browser executes the embedded program with a small instruction interpreter, a bitmap and sprite renderer, and approximate SID synthesis. Timing is frame-based. Hardware behaviour, VIC-II contention and analogue SID output have not been verified on a physical machine.

## Build and checks

Run `python3 build.py` with Python 3.10+ to regenerate both PRGs and HTML files from the generator and player.html. No network access or packages are required for the build.

* `node verify.cjs` runs the full show with the browser interpreter. Use Node 20+.
* `node game-test.cjs` plays through a loss, restart and win.
* `python3 cycles.py` uses the optional py65 package to measure instruction cycles between raster polls. It excludes video DMA.
