"""What the diagnostic of a value written over an Annotated property on the class says (check:ide; never imported)."""

from __future__ import annotations

from . import CLASS_ACCESS_Settings


def write_on_the_class() -> None:
    CLASS_ACCESS_Settings.count = 5
    #                     ^diagnostic-contains "Once `CLASS_ACCESS_Settings` is registered, Blender frees the annotated property `count` a value is written over"
    #                     ^diagnostic-contains "Write the value on an instance"
