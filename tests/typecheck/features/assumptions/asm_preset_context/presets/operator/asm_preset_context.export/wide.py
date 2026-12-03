from typing import assert_type

import bpy

# The operator's redo panel applies the preset, with the operator as the active one.
op = bpy.context.active_operator  # ty: ignore[blender-assumed-preset-context]
assert_type(op.width, int)  # oracle-skip: stock ty keeps the stub's `Operator`
op.width = 1920
