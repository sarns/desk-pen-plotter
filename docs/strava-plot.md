# Plotting Strava activities

`firmware/tools/strava_plot.html` turns GPS tracks into G-code for the plotter with grblHAL. It draws the route, and if wanted the elevation profile, a title and the key figures. Several activities can go on one sheet, side by side or on top of each other.

## Where the tracks come from

- **As a page on claude.ai:** the page reads the activities through the Strava connector of the person who opens it. No Strava API key is needed. The page itself stores no tracks.
- **As a plain file:** open the HTML file in a browser and load GPX files. Everything runs in the browser; only the web font is loaded from outside.

Do not commit tracks, GPX files or generated G-code: this repository is public and routes show where people live.

## Drawing a sheet

1. Choose the activity, paper size and margin, then save the G-code. On claude.ai the file ends in `.txt`, CNCjs takes it as it is.
2. Send the commands shown under "Am Plotter" in the CNCjs console, in that order: `$H`, `M5`, then the move to the front left paper corner, for example `$J=G53 G90 X20 Y-305 F3000`.
3. Lay the paper with its front left corner exactly under the pen tip. Move the paper, not the pen.
4. Send the origin command shown, for example `G10 L2 P1 X20 Y-305`. It names the machine position, so the sheet always fits the travel.
5. Load the file with "Upload G-code" and run it.

`ALARM:2` means a target outside the travel, usually because the origin is wrong for the paper size. Press stop (■), then Reset, and start again at step 2. The same goes for every aborted run, see [After an aborted run](../firmware/README.md#after-an-aborted-run).

The page refuses drawings that leave the sheet, and sheets larger than 392 x 322 mm.

Defaults: F1500, pen down `M3 S1500`, pen up `M5`, 0.3 s wait after each. They can be changed under "Stift und Tempo".
