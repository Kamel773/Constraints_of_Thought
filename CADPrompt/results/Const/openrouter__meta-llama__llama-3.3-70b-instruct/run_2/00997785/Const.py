from cadquery import cq

# Create a regular hexagon with a specified side length
hexagon = cq.Workplane("XY").polygon(6, 1.50001)

# Extrude the hexagon to a specified height
hexagon_extruded = hexagon.extrude(0.409382)

# Draw a smaller square with specified side lengths centered at the same point as the hexagon
square = cq.Workplane("XY").rect(0.867904, 0.867904).center(0, 0)

# Rotate the square by 45 degrees to ensure none of its edges are parallel to the hexagon's edges
square_rotated = square.rotate((0, 0, 0), (0, 0, 1), 45)

# Extrude the square upwards by a specified height to create the appearance of a square on top of a hexagon
square_extruded = square_rotated.extrude(0.272921)

# Combine the hexagon and square to create the final 3D object
result = hexagon_extruded.union(square_extruded)

# Export the result as an STL file
result.val().exportStl("Const.stl")