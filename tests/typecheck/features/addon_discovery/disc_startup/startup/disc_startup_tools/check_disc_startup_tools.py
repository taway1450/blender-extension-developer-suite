from typing import assert_type

from bpy.types import Scene


def count(scene: Scene) -> None:
    assert_type(scene.disc_startup_count, int)
