from cadquery import cq

# Define the rectangle
rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)

# Define the trapezium
trap = (cq.Workplane("XY")
           .moveTo(0.1125, 0)
           .lineTo(0.1125, 0.3)
           .lineTo(0.4125, 0.3)
           .lineTo(0.4125, 0)
           .close()
           .extrude(0.75))

# Attach the trapezium to the rectangle
result = rect.union(trap.translate((0, -0.75/2 + 0.3/2, 0)))

# Save the result
result.val().exportStl("CoT.stl")