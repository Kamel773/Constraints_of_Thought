import cadquery as cq

# Parameters
cyl_diameter = 0.95
cyl_height = 0.475
rect_width = 0.76  # width (x direction)
rect_length = 0.7  # length (y direction)
rect_height = 0.2375  # vertical extrusion height

# Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)

# On the top face, center and extrude the rectangle
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .rect(rect_width, rect_length, forConstruction=False)
    .extrude(rect_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")