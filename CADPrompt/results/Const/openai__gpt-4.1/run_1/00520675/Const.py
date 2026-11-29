import cadquery as cq

# Step 1: Create the base cylinder
height = 0.6
diameter = 1.5
radius = diameter / 2.0
cyl = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Shell the top face inward by 0.075 units
shell_thickness = 0.075
# Select the top face (z == height)
cyl = cyl.faces("+Z").shell(-shell_thickness)

# Step 3: Move the cylinder so its base is centered at the origin
# By default, extrusion occurs along +Z from z=0, so base is already at z=0
# But to ensure, we move the solid so the base is at z=0 (if needed)
# Centering is already achieved, but we can ensure it explicitly
# (No translation needed, but code included for explicitness)
cyl = cyl.translate((0, 0, 0))

# Export the solid
cyl.val().exportStl("Const.stl")