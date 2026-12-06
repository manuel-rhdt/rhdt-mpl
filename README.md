# rhdt-mpl

Personal Matplotlib defaults: PDF output through [umbruch](https://github.com/manuel-rhdt/umbruch) in Display P3, Fira fonts,
twelve colormaps, hummingbird palettes and OKLab color helpers.

<img src="docs/features.svg" alt="Overview of the features" width="100%">

## Install

The package is not on PyPI; install it from this repository:

```shell
pip install "rhdt-mpl[math] @ git+https://github.com/manuel-rhdt/rhdt-mpl"
```

`[math]` adds math (`$...$`) in labels. `umbruch-matplotlib` and the `umbruch` engine it carries do
come from PyPI, so the install needs both git and PyPI access. Pin a commit for reproducible figures
(`@git+https://github.com/manuel-rhdt/rhdt-mpl@<sha>`), and `rhdt-mpl @ main` is what an unpinned
install gets.

For working on the package itself:

```shell
git clone https://github.com/manuel-rhdt/rhdt-mpl
cd rhdt-mpl
pip install -e ".[math]"        # or: uv pip install -e ".[math]"
```

Python 3.12 or newer, and Matplotlib 3.9 or newer (the floor of umbruch-matplotlib). The tests need
`pytest` and `pdffonts` from poppler: `pip install pytest && python -m pytest tests`.

## Use

```python
import rhdt_mpl                                   # before pyplot
import matplotlib.pyplot as plt
from umbruch_matplotlib import rich

fig, axs = plt.subplots(1, 2, figsize=(rhdt_mpl.TWO_COLUMN, 2.8))
axs[0].plot(x, y, color="rhdt:colibri:ruby")
axs[0].set_xlabel(rich("time <i>t</i> (ms)"))
axs[0].set_ylabel(r"$\hat\rho_{ij}(t)$")
axs[1].imshow(z)                                  # ok_orchid
rhdt_mpl.panel_labels(axs)                        # bold a, b, ...
fig.savefig("fig.pdf")
```

## Sizes

```python
plt.subplots(figsize=rhdt_mpl.figsize(1))                # one column (default), 246 pt wide
plt.subplots(1, 2, figsize=rhdt_mpl.figsize(2))          # two columns, 510 pt wide
plt.subplots(2, 2, figsize=rhdt_mpl.figsize(2, height=5))
```

Saved pages have exactly this size; constrained layout fits the labels inside.

## Palettes

<img src="docs/colors.svg" alt="Palettes, cycles, named colors" width="100%">

```python
rhdt_mpl.palette("okabe-ito")                    # list of hex colors
rhdt_mpl.palette("colibri", ["ruby", "jade"])    # select and order by name
rhdt_mpl.set_cycle("ok8")                        # any palette, or "ok-print"
ax.set_prop_cycle(rhdt_mpl.cycle("ok6"))         # per axes
ax.plot(x, y, color="rhdt:colibri:ruby")         # rhdt:<palette>:<name>
ax.plot(x, y, color="rhdt:ruby")                 # short form: default palette (colibri)
```

All names with their colors: [docs/colors.md](docs/colors.md).

<img src="docs/colibri.svg" alt="The colibri palette and the hummingbird species palettes" width="100%">

```python
rhdt_mpl.palette("starfrontlet")                     # gorget, crown, mantle, rump
ax.plot(x, y, color="rhdt:starfrontlet:gorget")      # the accent
ax.plot(x, theory, color="k", lw=2)                  # the theory line
ax.plot(x, other, color="rhdt:starfrontlet:rump")    # a quiet one
```

## Colormaps

<img src="docs/colormaps.svg" alt="The twelve colormaps" width="100%">

```python
plt.imshow(z)                                              # ok_orchid, the default
plt.imshow(z, cmap="ok_ember")                             # also ok_lagoon
plt.imshow(z, cmap="ok_blue_r")                            # single-hue: ok_blue, ok_teal, ok_green, ok_orange, ok_red, ok_purple, ok_pink
plt.imshow(z, cmap="ok_ruby_sapphire", vmin=-m, vmax=m)    # diverging; also ok_green_magenta
```

<img src="docs/cmap_wigner.svg" alt="The Wigner function of a cat state in the two diverging maps" width="100%">

<img src="docs/cmap_fields.svg" alt="A random field in ok_orchid, ok_ember and ok_lagoon" width="100%">

<img src="docs/cmap_curves.svg" alt="Curves colored by damping, and a density in ok_blue_r" width="100%">

## Math

<img src="docs/math.svg" alt="Blackbody spectra and damped Rabi oscillations, with the Lindblad equation, a two-level Hamiltonian and Planck's law set below" width="100%">

```python
ax.set_ylabel(r"$B_\nu(T)\ (10^{-9}\,\mathrm{W\,m^{-2}\,Hz^{-1}\,sr^{-1}})$")
ax.annotate(r"$\nu_{\max}=\dfrac{2.82\,k_B T}{h}$", xy=peak, xytext=(1.25, 32))
fig.text(0.1, 0.1, r"$\dot\rho=-\dfrac{i}{\hbar}[H,\rho]+\sum_k\gamma_k\left(L_k\rho L_k^\dagger-\dfrac{1}{2}\{L_k^\dagger L_k,\rho\}\right)$")
```

## OKLab helpers

<img src="docs/oklab_helpers.svg" alt="The OKLab helpers applied to the colibri colors" width="100%">

```python
from rhdt_mpl import oklab

oklab.muted("rhdt:colibri:amber")           # same hue, less chroma, a bit lighter
oklab.family("rhdt:colibri:sapphire", 3)    # three lightness steps of one hue
oklab.lighten("rhdt:colibri:sapphire", 0.1)
oklab.rotate_hue("rhdt:colibri:jade", -20)
oklab.mix("rhdt:colibri:ruby", "rhdt:colibri:sapphire", 0.3)
oklab.adjust("rhdt:colibri:ruby", dL=0.05, scale_C=0.8)
```

## Display P3

Colors are Display P3 numbers. Colors you write yourself (hex, names, built-in colormaps) are not converted:

```python
rhdt_mpl.from_srgb("tab:blue")           # sRGB color -> Display P3 numbers
rhdt_mpl.use(color_space="srgb")         # opt out
```

## Development

```
python examples/make_docs.py             # regenerate docs/ (needs pdftocairo and pikepdf)
python -m pytest tests
```

Hummingbird colors: Beltran, Shultz & Parra, [Dryad](https://doi.org/10.5061/dryad.02v6wwq8w). Fonts (Fira Sans, Fira Mono, Fira Math, Noto Serif): SIL Open Font
License 1.1, see `src/rhdt_mpl/fonts/`.

## License

MIT, see `LICENSE`. The bundled fonts are SIL Open Font License 1.1, see
`src/rhdt_mpl/fonts/`.
