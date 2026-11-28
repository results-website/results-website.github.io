"""Measure a horizontal support in world XY from a segmented, calibrated depth image."""

import numpy as np


def support_from_depth(
    depth_z,
    support_pixels,
    intrinsics,
    camera_to_world,
    center_xy,
    half_extent_xy,
    surface_z,
    pitch=0.0025,
    tolerance=0.003,
):
    """Depth is optical Z in metres. Camera coordinates are right/down/forward.

    Return (world XY of the lower-left cell edge, pitch in metres, boolean Y-by-X mask).
    The input mask must identify the support surface. Occluded or unknown pixels stay false.
    The reference height is the height measured on that surface in the robot world frame.
    """
    depth = np.asarray(depth_z)
    pixels = np.asarray(support_pixels)
    extent = np.asarray(half_extent_xy, dtype=float)
    if (
        depth.ndim != 2
        or pixels.shape != depth.shape
        or pixels.dtype != bool
        or extent.shape != (2,)
        or np.any(extent <= 0)
        or pitch <= 0
    ):
        raise ValueError("Invalid segmented depth image or metric grid")
    origin = np.asarray(center_xy) - extent
    nx, ny = np.ceil(2 * extent / pitch).astype(int)
    y, x = np.indices((ny, nx))
    world = np.stack(
        [
            origin[0] + (x + 0.5) * pitch,
            origin[1] + (y + 0.5) * pitch,
            np.full(x.shape, surface_z),
        ],
        axis=-1,
    )
    camera = (world - camera_to_world[:3, 3]) @ camera_to_world[:3, :3]
    z = camera[..., 2]
    image = camera @ intrinsics.T
    uv = np.rint(image[..., :2] / np.where(z > 0, z, 1)[..., None]).astype(int)
    u, v = uv[..., 0], uv[..., 1]
    seen = (z > 0) & (u >= 0) & (u < depth.shape[1]) & (v >= 0) & (v < depth.shape[0])
    mask = np.zeros(x.shape, dtype=bool)
    measured = depth[v[seen], u[seen]]
    mask[seen] = (
        pixels[v[seen], u[seen]]
        & np.isfinite(measured)
        & (measured > 0)
        & (np.abs(measured - z[seen]) <= tolerance)
    )
    return origin, float(pitch), mask
