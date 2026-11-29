import cadquery as cq

# Create the cylinder
cylinder_height = 0.468766
diameter = 1.31858
cylinder = cq.Workplane("XY").circle(diameter / 2).extrude(cylinder_height)

# Create the rectangular prism (box)
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075
prism = cq.Workplane("XY").box(prism_length, prism_width, prism_height)

# Position the prism horizontally on top of the cylinder, aligning centers
# The prism should be moved up by (cylinder_height / 2) + (prism_height / 2) along Z
prism = prism.translate((0, 0, (cylinder_height / 2) + (prism_height / 2)))

# Combine the two solids
result = cylinder.union(prism)

# Export as STL
result.val().exportStl("CoT_RS.stl")