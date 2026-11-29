import cadquery as cq

# Parameters
cyl_diameter = 1.27949
cyl_height = 1.27949  # Assuming height same as diameter unless specified
rect_length = 0.787604
rect_width = 0.506095

# 1. Create the base circle and extrude to cylinder
result = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# 2. Cut a centered rectangle through the cylinder
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_length, rect_width, centered=True)
    .cutBlind(-cyl_height)
)

# 3. Export as STL
result.val().exportStl("MCTS.stl")