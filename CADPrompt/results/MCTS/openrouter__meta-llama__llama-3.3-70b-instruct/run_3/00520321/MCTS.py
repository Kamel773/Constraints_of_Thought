from cadquery import cq

# Step 1: Sketch a rectangle with a length of 1.23418 units and a width of 0.617188 units to serve as the base of the rectangular prism.
rect_prism = cq.Workplane("XY").rect(1.23418, 0.617188)

# Step 2: Extrude the sketched rectangle to a height of 0.75 units to form the rectangular prism.
rect_prism = rect_prism.extrude(0.75)

# Step 3: Create two short cylinders with a height of 0.140625 units and a diameter of 0.380469 units, positioning them symmetrically at the bottom of the rectangular prism with a specified padding from the edges.
cyl1 = cq.Workplane("XY").circle(0.380469/2).extrude(0.140625)

# Position the first cylinder with the specified padding from the edge
x_pos = (1.23418 - 0.380469 - 2 * 0.118359) / 2 + 0.118359 + 0.380469 / 2
z_pos = -0.75 + 0.140625 / 2  # Adjusted z position to center at the bottom face

cyl1 = cyl1.translate((x_pos, 0, z_pos))

# Create and position the second cylinder symmetrically
x_pos = -(1.23418 - 0.380469 - 2 * 0.118359) / 2 - 0.118359 - 0.380469 / 2
z_pos = -0.75 + 0.140625 / 2

cyl2 = cq.Workplane("XY").circle(0.380469/2).extrude(0.140625).translate((x_pos, 0, z_pos))

# Step 4: Align and fuse the cylinders to the bottom face of the rectangular prism, ensuring they are centered and evenly spaced with the specified padding from the edges of the prism's length.
result = rect_prism.union(cyl1).union(cyl2)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")