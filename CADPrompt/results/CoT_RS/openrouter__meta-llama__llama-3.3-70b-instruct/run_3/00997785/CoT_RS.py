from cadquery import cq

# Create a regular hexagon with a side length of 1.50001 units and extrude it to a height of 0.409382 units
result = (cq.Workplane("XY")
           .polygon(6, 1.50001)
           .extrude(0.409382)
           )

# Draw a smaller square with side lengths of 0.867904 units, centered at the same point as the hexagon
square = (cq.Workplane("XY")
           .rect(0.867904, 0.867904)
           .rotate((0,0,1), (0,0,0), 45)
           )

# Extrude this square upwards by 0.272921 units to create the appearance of a square placed on top of a hexagon
result = (result
           .union(square.extrude(0.272921).translate((0,0,0.409382)))
           )

# Save the output with .val().exportStl("CoT_RS.stl")
result.val().exportStl("CoT_RS.stl")