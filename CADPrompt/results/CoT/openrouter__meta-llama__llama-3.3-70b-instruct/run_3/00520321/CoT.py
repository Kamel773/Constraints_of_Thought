from cadquery import cq

# Create a rectangular prism
lego_block = cq.Workplane("XY").rect(1.23418, 0.617188).extrude(0.75)

# Create two short cylinders
cylinder1 = cq.Workplane("XY").circle(0.1902345).extrude(0.140625)

# Position the first cylinder at the bottom of the prism, centered
lego_block = lego_block.union(cq.Workplane("XY").add(cylinder1).translate([(1.23418/2) - (0.380469/2) - 0.118359, 0, 0]))

# Position the second cylinder at the bottom of the prism, centered and symmetric to the first cylinder
lego_block = lego_block.union(cq.Workplane("XY").add(cylinder1).translate([(1.23418/2) + (0.380469/2) + 0.118359, 0, 0]))

# Save the output as an STL file
lego_block.val().exportStl("CoT.stl")