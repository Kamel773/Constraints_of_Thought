import cadquery as cq

# Dimensions
length = 0.75          # X direction
width = 0.375          # Y direction
height = 0.015611      # Z direction
hole_dia = 0.09375     # Diameter of the hole
padding = 0.015625     # Padding from edges

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width, centered=False)
    .extrude(height)
)

# Position of the hole center (top right corner with padding)
hole_center_x = length - padding - hole_dia / 2
hole_center_y = width - padding - hole_dia / 2

# Add the hole
result = (
    result.faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")  # Changed from 'Origin' to valid value
    .pushPoints([(hole_center_x, hole_center_y)])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("CoT.stl")
