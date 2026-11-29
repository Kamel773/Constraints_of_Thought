from cadquery import cq

cq = cq

# Create a regular hexagon with a specified side length
hexagon = cq.Workplane("XY").polygon(6, 1.50001)

# Extrude the hexagon to a specified height
extruded_hexagon = hexagon.extrude(0.409382)

# Create a smaller square with specified side lengths
square = cq.Workplane("XY").rect(0.867904, 0.867904)

# Center the square at the same point as the hexagon
# No explicit centering is needed in CadQuery as it uses the workplane origin
# by default. The square and hexagon will be centered around the origin (0,0).

# Rotate the square by 45 degrees
rotated_square = square.rotate(45, (0,0,1))

# Extrude the rotated square upwards to a specified height
extruded_square = rotated_square.extrude(0.272921)

# Combine the extruded hexagon and square into a single solid object
result = extruded_hexagon.union(extruded_square)

# Export the result as an STL file
result.val().exportStl("Const.stl")