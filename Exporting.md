# Export Options

## Plain HTML

`marimo export html '.\Flat Rated Turbine Engines.py' -o .\docs\FlatRatedTurbineEngines.html`

## WASM Case

`marimo export html-wasm '.\Flat Rated Turbine Engines.py' -o .\docs\FlatRatedTurbineEngines.html --mode edit`

Then manually edit `.\docs\FlatRatedTurbingEngines.html` and change `auto_instantiate` to `true` within `runtime`.

`"runtime": {"auto_instantiate": true,`