import cadquery as cq

# Parameters
total_length = 0.848067
rect_width = 0.197368
circle1_diameter = 0.157782  # small end
d_circle1 = circle1_diameter
circle2_diameter = 0.196626  # large end
d_circle2 = circle2_diameter
extrude_thickness = 0.05  # arbitrary thickness, can be adjusted
hole_diameter = 0.094737

# Center-to-center distance between the two ends:
# The rectangle's length is the total length minus the radii on both ends
rect_length = total_length - (d_circle1/2) - (d_circle2/2)

# Start with a 2D workplane
result = (
    cq.Workplane("XY")
    # Draw rectangle, center at origin
    .rect(rect_length, rect_width)
    # Move to left end, add small circle
    .moveTo(-rect_length/2, 0)
    .circle(d_circle1/2)
    # Move to right end, add large circle
    .moveTo(rect_length/2, 0)
    .circle(d_circle2/2)
    # Build the composite profile
    .consolidateWires()  # optional: clean up the wires
    # Extrude to thickness
    .extrude(extrude_thickness)
)

# Cut hole in the small circle (left end)
hole1_center = (-rect_length/2, 0)
result = (
    result
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .moveTo(hole1_center[0], hole1_center[1])
    .hole(hole_diameter)
)

# Cut hole in the large circle (right end)
hole2_center = (rect_length/2, 0)
result = (
    result
    .faces('>Z').workplane(centerOption="CenterOfMass")
    .moveTo(hole2_center[0], hole2_center[1])
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("ToT.stl")