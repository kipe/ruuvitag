# RuuviTag
> A simple and clean Python library for [RuuviTag](https://ruuvi.com/ruuvitag-specs/)

## Installation
Decoding advertisement bytes with `RuuviTag.parse()` (for example payloads
relayed by a Ruuvi Gateway) needs no Bluetooth stack:

```sh
pip install git+https://github.com/kipe/ruuvitag.git
```

Live scanning (`RuuviTag.scan()` and `RuuviDaemon`) is based on
[bluepy](https://github.com/IanHarvey/bluepy), installed with the `scan` extra.
It compiles `bluepy-helper`, which requires `glib2` development packages.
On Debian-based systems the installation goes a bit like:

```sh
sudo apt-get install libglib2.0-dev
pip install "ruuvitag[scan] @ git+https://github.com/kipe/ruuvitag.git"
```

Without the extra, scanning raises an `ImportError` telling you to install it.

## Usage
For basic usage, you can just run `RuuviTag.scan()` in a loop, like this:

```python
from ruuvitag import RuuviTag

while True:
    for tag in RuuviTag.scan():
        print(tag)
```

`RuuviTag.parse()` supports data formats 3, 5, 6 and E1. Live scan via
bluepy (`RuuviTag.scan()` and `RuuviDaemon`) returns format 6 only, because
bluepy only receives classic 31-byte adverts. Format E1 is a longer
Bluetooth 5 advert. To decode E1, pass those advert bytes to
`RuuviTag.parse()` yourself.

For more complicated examples including threading, and motion detection,
see `examples` directory.
