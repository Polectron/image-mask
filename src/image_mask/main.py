import argparse
import random

import matplotlib.pyplot as plt
from PIL.Image import Image, frombytes
from PIL.Image import open as open_image


def display_images(*images: Image) -> None:
    figure, axes = plt.subplots(1, len(images))
    for i, (axis, image) in enumerate(zip(axes, images)):
        axis.imshow(image)
        axis.set_title(i)
        axis.axis("off")
    figure.tight_layout()
    plt.show()


CHOICES = [
    ((True, True), (False, False)),
    ((False, False), (True, True)),
    ((True, False), (True, False)),
    ((False, True), (False, True)),
    ((True, False), (False, True)),
    ((False, True), (True, False)),
]


def generate_noise(width: int, height: int) -> list[list[bool]]:
    noise = [[False for _ in range(width)] for _ in range(height)]

    for y in range(0, height, 2):
        for x in range(0, width, 2):
            n = random.choice(CHOICES)
            noise[y][x] = n[0][0]
            noise[y][x + 1] = n[1][0]
            noise[y + 1][x] = n[0][1]
            noise[y + 1][x + 1] = n[1][1]

    return noise


def mask_to_image(mask: list[list[bool]]) -> Image:
    w = len(mask[0])
    h = len(mask)

    data = bytearray()
    for row in mask:
        for pixel in row:
            data.extend([0, 0, 0, 255 if pixel else 0])

    return frombytes("RGBA", (w, h), data)


def mask_from_image_and_noise(image: Image, noise: list[list[bool]]) -> list[list[bool]]:
    og_image_mask = [[False for _ in row] for row in noise]

    pixels = image.convert("RGBA").load()
    assert pixels

    for y in range(0, image.height * 2, 2):
        for x in range(0, image.width * 2, 2):
            if pixels[x//2, y//2] == (0, 0, 0, 0):
                og_image_mask[y][x] = noise[y][x]
                og_image_mask[y][x + 1] = noise[y][x + 1]
                og_image_mask[y + 1][x] = noise[y + 1][x]
                og_image_mask[y + 1][x + 1] = noise[y + 1][x + 1]
            else:
                og_image_mask[y][x] = not noise[y][x]
                og_image_mask[y][x + 1] = not noise[y][x + 1]
                og_image_mask[y + 1][x] = not noise[y + 1][x]
                og_image_mask[y + 1][x + 1] = not noise[y + 1][x + 1]

    return og_image_mask


def combine_masks(
    mask_a: list[list[bool]], mask_b: list[list[bool]]
) -> list[list[bool]]:
    return [[mask_a[y][x] or mask_b[y][x] for x in range(len(mask_a[y]))] for y in range(len(mask_a))]


def generate_images(image_path: str) -> tuple[Image, Image, Image]:
    with open_image(image_path) as og_image:
        noise = generate_noise(og_image.width * 2, og_image.height * 2)
        noise_image = mask_to_image(noise)

        masked_image = mask_from_image_and_noise(og_image, noise)
        masked_image_image = mask_to_image(masked_image)

        combined_masks = combine_masks(noise, masked_image)
        combine_masks_image = mask_to_image(combined_masks)

        return noise_image, masked_image_image, combine_masks_image


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate and display image masks for an input image."
    )
    parser.add_argument("image", help="path to the input image")
    args = parser.parse_args()

    images = generate_images(args.image)
    display_images(*images)


if __name__ == "__main__":
    main()
