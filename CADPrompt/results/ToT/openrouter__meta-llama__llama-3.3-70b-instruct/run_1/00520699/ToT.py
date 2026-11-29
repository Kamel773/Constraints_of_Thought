from cadquery import Assembly
from cadquery import cq

# Create a new assembly
assembly = Assembly()

# Create a small cylinder
cylinder = cq.Workplane("XY").circle(0.075).extrude(0.0375)

# Create a long rectangle
rectangle = cq.Workplane("XY").rect(0.691425, 0.093715).extrude(0.02625)

# Position the rectangle at the top edge of the circle
rectangle = rectangle.translate((0, 0, 0.0375 - 0.02625))

# Combine the cylinder and rectangle
thermometer = cylinder.union(rectangle)

# Rotate the entire assembly for proper orientation
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Export the result as an STL file
result = thermometer.val().exportStl("ToT.stl")