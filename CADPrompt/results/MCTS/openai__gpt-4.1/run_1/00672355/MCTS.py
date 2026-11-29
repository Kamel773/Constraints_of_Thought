import cadquery as cq

# Parameters
cylinder_diameter = 0.95
cylinder_height = 0.475
rect_width = 0.76         # Width (X direction)
rect_length = 0.7        # Length (Y direction)
rect_height = 0.0275     # Rectangle 'height' for sketch
rect_extrude_height = 0.2375  # Extrude rectangle to this height (about half the cylinder)

# 1. Create the base cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_diameter / 2)
    .extrude(cylinder_height)
)

# 2. On the top face, sketch the rectangle and extrude
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect_width, rect_length, forConstruction=False)
    .extrude(rect_extrude_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")