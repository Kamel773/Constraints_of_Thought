import cadquery as cq
import math

# Step 1: Create the base hexagon
side_length = 1.50001
hex_height = 0.409382

# Calculate the distance from center to vertex for a regular hexagon
radius = side_length  # For a regular hexagon, side length == radius

hex_solid = (
    cq.Workplane("XY")
    .polygon(6, 2 * radius * math.sin(math.pi/6))  # polygon expects distance across flats
    .extrude(hex_height)
)

# Step 2: Create the rotated square
square_side = 0.867904
square_height = 0.272921

# The square will be centered at the same point as the hexagon and placed on top
# Rotate by 45 degrees so its edges are not parallel to hexagon's edges
square_solid = (
    cq.Workplane("XY")
    .workplane(offset=hex_height)
    .rect(square_side, square_side)
    .rotate((0,0,0), (0,0,1), 45)
    .extrude(square_height)
)

# Step 3: Combine both solids
result = hex_solid.union(square_solid)

# Export to STL
result.val().exportStl("CoT.stl")