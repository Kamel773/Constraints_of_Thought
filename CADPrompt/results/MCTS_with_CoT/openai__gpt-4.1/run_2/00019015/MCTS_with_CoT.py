import cadquery as cq

# Dimensions
cyl_height = 0.468766
cyl_diameter = 1.31858
cyl_radius = cyl_diameter / 2
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create cylinder centered at origin
cylinder = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Calculate Z position for the center of the prism so its bottom sits on top face of cylinder
prism_center_z = cyl_height + prism_height / 2

# Create rectangular prism and move it above the cylinder
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height).translate((0, 0, prism_center_z))

# Combine cylinder and prism
result = cylinder.union(prism)

# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")