# image-mask

A small demonstration of visual cryptography for images. The program generates
two masks whose combination reveals the input image.

![Example output showing two masks and their combined image](Figure_1.png)

## Install

Install [uv](https://docs.astral.sh/uv/), then sync the project dependencies:

```bash
uv sync
```

## Run

Pass the path to an image:

```bash
uv run image-mask path/to/image.png
```

## Credits

Inspired by this [visual cryptography demonstration](https://www.youtube.com/watch?v=LF8mjTXjNGs)
and based on Naor and Shamir's paper, [Visual Cryptography (1994)](https://www.torsten-schuetze.de/sommerakademie2009/papers/Naor_Shamir_Visual_Cryptography_1994.pdf#page=1).
