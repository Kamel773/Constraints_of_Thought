import cadquery as cq

# Trapezoid parameters
length = 0.75  # along X
width = 0.340821  # along Y
height = 0.031444  # extrusion height
right_margin = 0.16366
left_margin = 0.117823

# Outer trapezoid corner points (in the XY plane)
# Points: bottom left, bottom right, top right, top left
outer_pts = [
    (0, 0),  # bottom left
    (length, 0),  # bottom right
    (length - right_margin, width),  # top right
    (left_margin, width),  # top left
]

# Create the outer trapezoid wire
outer_wire = cq.Workplane("XY").polyline(outer_pts).close()

# Extrude to create the solid
trapezoid = outer_wire.extrude(height)

# Offset for the inner trapezoidal hole
offset = 0.047166

# Calculate inner trapezoid points by offsetting each edge
inner_pts = [
    (0 + offset, 0 + offset),  # bottom left
    (length - offset, 0 + offset),  # bottom right
    (length - right_margin - offset, width - offset),  # top right
    (left_margin + offset, width - offset),  # top left
]

# Create the inner trapezoidal wire (for the hole)
inner_wire = cq.Workplane("XY").polyline(inner_pts).close()

# Cut the inner trapezoid through the solid
final = trapezoid.cut(inner_wire.extrude(height))

# Export the result
final.val().exportStl("CoT.stl")
