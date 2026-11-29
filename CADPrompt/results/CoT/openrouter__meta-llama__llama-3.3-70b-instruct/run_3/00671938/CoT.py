from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

# Create the first cylinder
cylinder1 = cq.Workplane('XY').circle(radius).extrude(height)

# Create the second cylinder
cylinder2 = cq.Workplane('XY').circle(radius).extrude(height)

# Combine the cylinders
combined = cylinder1.union(cylinder2)

# Save the combined shape to an STL file
combined.val().exportStl('CoT.stl')