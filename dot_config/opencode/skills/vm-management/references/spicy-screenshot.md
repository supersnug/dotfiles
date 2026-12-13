# spicy-screenshot — save one guest display frame

Select the running guest's [SPICE endpoint](spicy.md). Capture only a screen the user intends to save; console frames may contain private data. Choose a new file in a private output directory rather than using the default `spicy-screenshot.ppm`:

```sh
(umask 077; spicy-screenshot --uri="$spice_uri" --out-file="$new_ppm")
file -- "$new_ppm"
```

Run the client as the desktop user. A successful capture should be a nonempty PPM image of the expected dimensions, regardless of its filename extension. A blank frame and an authentication failure are different outcomes; compare with the interactive viewer. Avoid putting passwords in a URI or command-line option. `spicy-screenshot --help` lists the installed options.
