"""The add-on's own registrations are seen; those of a file its build leaves out are not."""

from __future__ import annotations

from typing import assert_type

import bpy
from bpy.types import Scene


def registrations(scene: Scene) -> None:
    assert_type(scene.disc_build_paths_count, int)
    scene.disc_build_paths_seed  # ty: ignore[missing-attribute]  # bare-ok: must stay missing: the build leaves `dev/` out
