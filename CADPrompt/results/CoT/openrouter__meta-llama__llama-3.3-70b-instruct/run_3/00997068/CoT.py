from cadquery import cq

# Create a rectangle with specific dimensions
rect = cq.Workplane("XY").rect(0.74801, 0.00875).extrude(0.03125)

# Create a small rectangular cutout
cutout = cq.Workplane("XY").rect(0.1625, 0.0125).translate((0.01875, -0.00875/4))
# Cut out the small rectangle from the original rectangle
result = rect.cut(cutout.extrude(0.03125, combine=True))

# Save the output as an STL file
result.val().exportStl("CoT.stl")