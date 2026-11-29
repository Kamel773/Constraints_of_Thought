from cadquery import cq

# Step 1: Create a sketch of the base rectangle.
base_rect = cq.Workplane("XY").rect(0.5, 0.75)

# Step 2: Extrude the base rectangle to form the lower block.
lower_block = base_rect.extrude(0.15)

# Step 3: Create a sketch of the upper rectangle.
upper_rect = cq.Workplane("XY").rect(0.5, 0.35).translate((0, -0.2, 0))

# Step 4: Extrude the upper rectangle to form the smaller block on top.
upper_block = upper_rect.extrude(0.15)

# Step 5: Create a circular hole through the center of the upper block.
cylinder = cq.Workplane("XY").circle(0.1).extrude(0.3)

# Step 6: Combine the blocks and subtract the hole, then adjust the position of the entire model to align with the origin.
result = (lower_block.add(upper_block)).cut(cylinder).translate((-0.25, -0.375, -0.15))

# Export the result as an STL file.
result.val().exportStl("Const.stl")