from cadquery import cq

# Step 1: Create a sketch of the base rectangle
base_rect = cq.Workplane("XY").rect(0.5, 0.75)

# Step 2: Extrude the base rectangle to form the lower block
lower_block = base_rect.extrude(0.15)

# Step 3: Create a sketch of the upper rectangle on top of the base
upper_rect = cq.Workplane("XY").rect(0.5, 0.35).translate((0, 0.2, 0.15))

# Step 4: Extrude the upper rectangle to form the smaller block
upper_block = upper_rect.extrude(0.15)

# Step 5: Create a circular hole through the center of the upper block
hole = cq.Workplane("XY").circle(0.1).extrude(0.3).translate((0, 0.2, 0))

# Combine all parts
model = lower_block.union(upper_block).cut(hole)

# Step 6: Adjust the position of the model to align with the origin
model = model.translate((0, -0.2, -0.075))

# Export the model as STL
model.val().exportStl("Const.stl")