import cadquery as cq

# Step 1: Create the main cylinder body
cylinder_height = 0.6
cylinder_diameter = 1.5
cylinder_radius = cylinder_diameter / 2
cyl = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Step 2: Shell the top face inward by 0.075 units
shell_thickness = 0.075
# Select the top face for shelling
cyl_shelled = cyl.faces("+Z").shell(-shell_thickness)

# Step 3: Translate the cylinder so that its base is centered at the origin
# The default extrusion is in +Z, so base is at Z=0. We need to move it so base is at Z=0 (already is),
# but to follow the instruction, ensure the base is at Z=0, not the center.
# However, CadQuery already builds from base at Z=0, so no translation needed.
# But if origin must be at base center, we can explicitly move to (0,0,0)
final_obj = cyl_shelled.translate((0, 0, 0))

# Export to STL
final_obj.val().exportStl("Const.stl")