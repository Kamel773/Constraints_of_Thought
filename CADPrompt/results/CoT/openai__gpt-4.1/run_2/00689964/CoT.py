import cadquery as cq

# Step 1: Draw a regular hexagon with side length 0.61859 units
hex_side = 0.61859
hex_height = 0.214286
bolt_diameter = 0.321427
bolt_height = 0.75025

# Calculate the radius of the circumscribed circle of the hexagon
import math
hex_radius = hex_side / (2 * math.sin(math.pi / 6))

# Start a CadQuery workplane
result = (
    cq.Workplane("XY")
    # Draw hexagon
    .polygon(6, 2*hex_radius)
    .extrude(hex_height)
    # Draw the bolt (cylinder) on top of the hex head
    .faces(">Z")
    .workplane()
    .circle(bolt_diameter / 2)
    .extrude(bolt_height)
)

# Export the result as an STL file
result.val().exportStl("CoT.stl")