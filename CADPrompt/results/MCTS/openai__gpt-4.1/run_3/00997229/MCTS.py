import cadquery as cq

# Parameters
rect_length = 0.848067
rect_width = 0.197368
extrude_thickness = 0.025  # Reasonable thickness for a wrench

# End circle diameters
circle1_diam = 0.157782  # Smaller circle
circle2_diam = 0.196626  # Larger circle

# Hole diameters
hole_diam = 0.094737  # Both holes are the same size

# Calculate centers for the two end circles
half_length = rect_length / 2
half_width = rect_width / 2

# The rectangle is centered at (0, 0)
circle1_center = (-half_length, 0)
circle2_center = (half_length, 0)

# Begin sketch
result = (
    cq.Workplane("XY")
    # Draw the main rectangle
    .rect(rect_length, rect_width)
    # Add circle at one end
    .pushPoints([circle1_center])
    .circle(circle1_diam / 2)
    # Add circle at the other end
    .pushPoints([circle2_center])
    .circle(circle2_diam / 2)
    # Combine into one profile
    .combine()  # Ensure sketch is a single profile
    # Extrude to give thickness
    .extrude(extrude_thickness)
)

# Make holes in the two circular ends
# Both holes are centered at their respective circle centers
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .pushPoints([circle1_center, circle2_center])
    .hole(hole_diam)
)

# Export to STL
result.val().exportStl("MCTS.stl")