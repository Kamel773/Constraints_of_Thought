from cadquery import cq

cq = cq
# Create a workplane to draw on
workplane = cq.Workplane("XY")

# Draw a regular hexagon with a side length of 1.50001 units
hexagon = workplane.polygon(6, 1.50001)

# Extrude the hexagon to a height of 0.409382 units
hexagon_extruded = hexagon.extrude(0.409382)

# Draw a smaller square with side lengths of 0.867904 units, centered at the same point as the hexagon
square = workplane.rect(0.867904, 0.867904)

# Rotate this square by 45 degrees so that none of its edges are parallel to the edges of the hexagon
square_rotated = square.rotate((0,0,1), (0,0,0), 45)

# Extrude this square upwards by 0.272921 units to create the appearance of a square placed on top of a hexagon
square_extruded = square_rotated.extrude(0.272921)

# Combine the hexagon and square into a single 3D object
result = hexagon_extruded.union(square_extruded)

# Save the output with .val().exportStl("ToT.stl")
result.val().exportStl("ToT.stl")