A script path's `startup` folder (`scripts/startup/` in Blender, the user's scripts folder): Blender imports each
package and module in it and calls its `register()` at every start (`bpy.utils.load_scripts`), in the same restricted
state as an add-on's. It calls `unregister()` only when it exists, and warns about a module without `register()`.
Each is checked as an add-on of its own, with no metadata.
