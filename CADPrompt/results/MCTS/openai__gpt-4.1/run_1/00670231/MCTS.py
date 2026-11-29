import cadquery as cq

# Dimensions
length = 0.9      # X direction (length)
width = 1.5       # Y direction (width)
height = 0.75     # Z direction (height)
hole_diameter = 0.45
hole_offset = 0.075  # Offset from center towards negative X (left)

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole center relative to part center (shifted along X by -hole_offset)
hole_center_x = -hole_offset  # Negative X is 'left' from center
hole_center_y = 0

# Add hole on top face, positioned as described
result = (
    result.faces(">Z")
    .workplane(centerOption="CenterOfMass")
    .center(hole_center_x, hole_center_y)
    .hole(hole_diameter)
)

# Export to STL
result.val().exportStl("MCTS.stl")