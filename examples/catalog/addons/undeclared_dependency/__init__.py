# /// catalog
# title = "A workspace add-on it uses without declaring it"
# section = "other-addons"
# status = "handled"
# safeguards = ["typechecker"]
# features = ["cross_addon"]
# ///
"""An add-on that reads what another workspace add-on registers, but does not list it under
`[tool.blender] uses`, does not see that add-on under `[blender] addon-visibility = "declared"` (the default under
`strictness = "strict"`, and the catalog's setting): the read is reported as missing, and the diagnostic names the
workspace add-on that gives it (`addons/_render_presets`) and the two ways to make it visible: declare it, or set
`addon-visibility = "workspace"` in the project's ty configuration, the default under the other presets, which makes
every add-on in the project see every other one (legacy add-ons included, which have no manifest to declare in)."""

from bpy.types import Scene


def samples(scene: Scene) -> int:
    return scene.render_presets.samples  # ty: ignore[missing-attribute]


def register():
    pass


def unregister():
    pass
