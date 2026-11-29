from cadquery import cq

# Create a circular sketch for the thermometer's base
cylinder = cq.Workplane('XY').circle(0.15 / 2).extrude(0.0375)

# Create a rectangular sketch for the thermometer's extension
rectangle = (
    cq.Workplane('XY')
    .rect(0.691425, 0.093715)
    .extrude(0.02625)
    .translate((0, 0, 0.0375 - 0.02625))
)

# Position the rectangle to extend from the circle
assembly = cylinder.union(rectangle)

# Rotate the entire assembly for proper orientation
result = assembly.rotate((1, 0, 0), (0, 0, 0), 90)

# Export the result as an STL file
result.val().exportStl('Const.stl')