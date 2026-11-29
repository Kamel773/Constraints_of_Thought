import cadquery as cq

# Dimensions
rect_length = 0.848067
rect_width = 0.197368
circle1_dia = 0.157782  # Smaller circle (left)
circle2_dia = 0.196626  # Larger circle (right)
hole_dia = 0.094737
thickness = 0.04  # Reasonable thickness for a wrench

# Calculate positions for the centers of the circles
half_length = rect_length / 2
half_width = rect_width / 2

# Centers of circles are at the ends of the rectangle
circle1_center = (-half_length, 0)
circle2_center = (half_length, 0)

# Create the 2D profile: rectangle + circles fused at both ends
profile = (
    cq.Workplane("XY")
    # Draw rectangle
    .rect(rect_length, rect_width)
    # Add circle at left end
    .pushPoints([circle1_center])
    .circle(circle1_dia / 2)
    # Add circle at right end
    .pushPoints([circle2_center])
    .circle(circle2_dia / 2)
)

# Extrude the profile
wrench = (
    profile
    .extrude(thickness)
)

# Drill holes in both ends
wrench = (
    wrench
    .faces("<Z")
    .workplane()
    .pushPoints([circle1_center, circle2_center])
    .hole(hole_dia)
)

# Export as STL
wrench.val().exportStl("CoT_RS.stl")
