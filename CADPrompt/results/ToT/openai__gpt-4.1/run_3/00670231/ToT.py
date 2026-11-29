import cadquery as cq

# Parameters
total_length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset = 0.075

# Calculate center point for hole (offset towards left along X axis)
hole_center_x = -offset  # Since (0,0) is the center of the rectangle
hole_center_y = 0

# Create the rectangular block
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
    # Add the hole
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter, height, (hole_center_x, hole_center_y))
)

# Export as STL
result.val().exportStl("ToT.stl")