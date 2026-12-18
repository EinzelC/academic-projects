import numpy as np


def spatial_filter(image, filter):
    image = np.asarray(image)
    kernel = np.asarray(filter)

    if image.ndim != 2:
        raise ValueError("image must be a two-dimensional grayscale array")
    if kernel.ndim != 2 or any(size == 0 or size % 2 == 0 for size in kernel.shape):
        raise ValueError("filter must be a non-empty, odd-sized two-dimensional array")

    rows, cols = image.shape
    filter_rows, filter_cols = kernel.shape
    row_padding = filter_rows // 2
    col_padding = filter_cols // 2
    padded_image = np.pad(
        image,
        ((row_padding, row_padding), (col_padding, col_padding)),
        mode="constant",
        constant_values=0,
    )
    filtered_image = np.zeros(
        image.shape, dtype=np.result_type(image.dtype, kernel.dtype, np.float64)
    )

    for filter_row in range(filter_rows):
        for filter_col in range(filter_cols):
            filtered_image += (
                kernel[filter_row, filter_col]
                * padded_image[
                    filter_row : filter_row + rows,
                    filter_col : filter_col + cols,
                ]
            )

    return filtered_image


def gradient_magnitude(image):
    horizontal_sobel = np.array(
        [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], dtype=float
    )
    vertical_sobel = np.array(
        [[-1, -2, -1], [0, 0, 0], [1, 2, 1]], dtype=float
    )

    horizontal_gradient = spatial_filter(image, horizontal_sobel)
    vertical_gradient = spatial_filter(image, vertical_sobel)
    return np.hypot(horizontal_gradient, vertical_gradient)


def find_edges(image, threshold):
    magnitudes = gradient_magnitude(image)
    return np.where(magnitudes > threshold, 255, 0).astype(np.uint8)
