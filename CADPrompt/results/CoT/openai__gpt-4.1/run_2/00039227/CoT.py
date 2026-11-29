import cadquery as cq

# Parameters
cylinder_diameter = 1.27949
cylinder_radius = cylinder_diameter / 2
cylinder_height = 1  # Arbitrary height since not specified
rect_length = 0.787604
rect_width = 0.506095

# Create the solid cylinder
result = (
    cq.Workplane("XY")
    .circle(cylinder_radius)
    .extrude(cylinder_height)
)

# Cut an empty rectangle (slot) through the center of the cylinder
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(rect_length, rect_width, forConstruction=False)
    .cutBlind(-cylinder_height)
)

# Export as STL
result.val().exportStl("CoT.stl")
