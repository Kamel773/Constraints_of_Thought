# Import the necessary CadQuery module
from cadquery import cq

# Create a new CadQuery part
base = cq.Workplane('XY').circle(0.15/2).extrude(0.0375)

# Create a long rectangle with dimensions 0.691425 units in length, 0.093715 units in width, and 0.02625 units in height
rect = cq.Workplane('XY').rect(0.691425, 0.093715).extrude(0.02625)

# Position the rectangle at the top edge of the circle and extend it
rect = rect.translate((0, 0, 0.0375 - 0.02625))

# Combine the base and rectangle into a single part
thermometer = base.union(rect)

# Rotate the entire part for proper orientation
thermometer = thermometer.rotate((0, 0, 0), (0, 1, 0), 90)

# Save the part as an STL file
result = thermometer.val().exportStl("CoT.stl")