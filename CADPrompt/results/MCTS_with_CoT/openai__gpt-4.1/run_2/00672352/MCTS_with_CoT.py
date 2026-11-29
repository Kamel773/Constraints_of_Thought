import cadquery as cq

# Dimensions
length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625

# Base rectangle on XY plane
result = cq.Workplane("XY").rect(length, width).extrude(height)

# Calculate hole center position (from center of rectangle)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add circular hole on the top face, positioned from top right corner
result = result.faces(">Z").workplane(centerOption="CenterOfMass").transformed(offset=(hole_x, hole_y, 0)).hole(hole_diameter)

# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")