import cadquery as cq
import math

# Parameters
hex_side = 1.50001
hex_height = 0.409382
square_side = 0.867904
square_height = 0.272921

# Start with a workplane
result = cq.Workplane("XY") \
    .polygon(6, 2 * hex_side * math.sin(math.pi/6)) \
    .extrude(hex_height)

# Draw the rotated square on top of the hexagon
result = result.faces('>Z').workplane(centerOption='CenterOfMass') \
    .rect(square_side, square_side) \
    .rotate((0,0,0), (0,0,1), 45) \
    .extrude(square_height)

# Export the result
result.val().exportStl("ToT.stl")