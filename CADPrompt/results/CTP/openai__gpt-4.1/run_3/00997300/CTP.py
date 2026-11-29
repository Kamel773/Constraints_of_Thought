import cadquery as cq
import math

# Create the initial cylinder
result = cq.Workplane('XY').circle(1.5/2).extrude(0.375)

# Add a center hole
result = result.faces('>Z').workplane().hole(0.1875)

# Define the angles for the holes
angles = [0, 120, 240]

# Drill holes at the specified angles
for theta in angles:
    x = 0.24375 * math.cos(math.radians(theta))
    y = 0.24375 * math.sin(math.radians(theta))
    result = result.faces('>Z').workplane().center(x, y).hole(0.1125)

# Export to STL
result.val().exportStl('CTP.stl')