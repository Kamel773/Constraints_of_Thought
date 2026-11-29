import cadquery as cq

# Parameters
cyl_height = 0.468766
cyl_diameter = 1.31858
cyl_radius = cyl_diameter / 2

prism_length = 1.5
prism_width = 0.1875
prism_height = 0.075

# 1. Create the cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# 2. Create the rectangular prism, centered on XY, then move it to sit on top of the cylinder
prism = (
    cq.Workplane("XY")
    .box(prism_length, prism_width, prism_height, centered=(True, True, False))
    .translate((0, 0, cyl_height))
)

# 3. Combine the prism with the cylinder
result = result.union(prism)

# Export to STL
result.val().exportStl("MCTS.stl")