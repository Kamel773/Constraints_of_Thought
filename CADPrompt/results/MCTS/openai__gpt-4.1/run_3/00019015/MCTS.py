import cadquery as cq

# Dimensions
cyl_diameter = 1.31858
cyl_height = 0.468766
prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# Create the base cylinder
result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# Create the rectangular prism
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, False))
    .translate((0, 0, cyl_height)) # Move the prism so its bottom sits on top of the cylinder
)

# Combine the prism with the cylinder
result = result.union(prism)

# Export to STL
result.val().exportStl("MCTS.stl")