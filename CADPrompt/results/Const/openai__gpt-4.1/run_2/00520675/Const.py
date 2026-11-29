import cadquery as cq

# Step 1: Create the main cylinder body
height = 0.6
outer_diameter = 1.5
outer_radius = outer_diameter / 2
shell_thickness = 0.075

# Create cylinder centered at (0,0,0) on the base
cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 2: Shell the top face inward by 0.075 units
# Identify the top face: normal in +Z, at z = height
# CadQuery's shell() expects faces to be selected
cylinder = cylinder.faces(">Z").shell(-shell_thickness)

# Step 3: Translate so base is centered at (0, 0, 0)
# Our cylinder is already built from z=0, so the base is at the origin
result = cylinder

# Export to STL
result.val().exportStl("Const.stl")