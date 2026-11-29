from cadquery import cq

# Create a small cylinder
cylinder = cq.Workplane('XY').circle(0.075).extrude(0.0375)

# Create a long rectangle
rectangle = cq.Workplane('XY').rect(0.691425, 0.093715).extrude(0.02625)

# Position the rectangle at the top edge of the circle
rectangle = rectangle.translate((0, 0, 0.0375 - 0.02625))

# Rotate the entire assembly for proper orientation
assembly = (cylinder + rectangle).rotate((0, 0, 0), (0, 1, 0), 90)

# Save the output as an STL file
assembly.val().exportStl("CoT_RS.stl")