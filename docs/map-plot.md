# Plotting maps

`firmware/tools/map_plot.html` turns any map section, from a district to a country, into G-code for the plotter with grblHAL. Open the file in a browser. It needs an internet connection, but no server and no API key.

## Where the map comes from

- **Map data:** vector tiles from [OpenFreeMap](https://openfreemap.org) in the OpenMapTiles scheme, made from OpenStreetMap data. The page asks only for the tiles of the chosen section.
- **Place search:** Nominatim, only when "Suchen" is pressed.
- **Map view:** MapLibre GL 5.6.0 from jsDelivr, pinned with a checksum.

The data is licensed under the ODbL. Leave "© OpenStreetMap" on the sheet if you give the map away or publish it.

## Choosing a section

Search for a place, or move and zoom the map under the frame. The frame has the shape of the drawing area, and what lies inside is plotted. Scale and rotation can also be typed in. The page starts with Berlin, 1:52 000 on A4 upright. Settings are kept in the browser.

## Layers and pens

Each layer is drawn with pen 1, 2 or 3. Colour, line width, feed and pen down value are set per pen. Every pen in use gets its own file, light colours first.

| Layer | At the start | Drawn as |
|---|---|---|
| Main roads | on, pen 1 | 1 to 3 parallel strokes, without lifting |
| Side roads, railway | on, pen 1 | single stroke |
| Water | on, pen 2 | shore and hatching |
| Driveways, buildings, borders | off, pen 1 | stroke or outline |
| Paths, woods and parks | off, pen 3 | stroke or outline, hatching if wanted |

Estimates for a city section at 1:52 000 on A4 (another city than the start section): about 14 min blue and 56 min black. With every layer on, fine detail and hatched woods it is close to 6 hours, mostly pen lifts. If a drawing takes too long, switch off driveways, paths and buildings first, or set the detail to "gröber".

Strokes that would run on top of others from the same pen are left out. Railway tunnels are not drawn.

## Drawing a sheet

1. Save one file per pen.
2. Home, lift the pen, move to the front left paper corner, place the paper and set the origin with the commands shown under "Am Plotter". This is the same procedure as in [Plotting Strava activities](strava-plot.md).
3. Run file 1. At the end the pen lifts and returns to the paper corner.
4. Swap the pen, load the next file and run it. Leave the paper where it is and do not set the origin again. The motors stay on (`$1=255`), so the position is kept. If the carriage was pushed, repeat `$H` only. After an aborted run follow [After an aborted run](../firmware/README.md#after-an-aborted-run).

## If the colours do not line up

Another pen may sit slightly differently in the holder. Switch on "Passkreuz am Rand zeichnen": every pen draws a small cross at the same spot in the front left margin. Measure how far a cross lies from the one of the first pen and enter it as "Versatz" of that pen, right and rear positive. The page subtracts it.

## Limits

The page refuses drawings that leave the sheet, and sheets larger than 392 x 322 mm. The most detailed tiles are zoom level 14, so sections below about 1:5000 look coarse. The time is an estimate from the acceleration and speed set in grblHAL.

Not yet plotted on the machine.
