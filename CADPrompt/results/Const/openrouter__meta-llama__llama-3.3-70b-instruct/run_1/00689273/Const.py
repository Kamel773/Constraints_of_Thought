from cadquery import cq

# Step 1: Create a short, wide cylinder as the base of the whistle
width = 0.325804
height = 0.325804
diameter = 0.651607
radius = diameter / 2
cylinder = cq.Workplane("XY").circle(radius).extrude(height)

# Step 2: Determine the radius of the cylinder for accurate placement of the rectangular block
# Already calculated in step 1

# Step 3: Add a rectangular block extruding outwards from the top, center of the cylinder
block_width = 0.201998
block_height = 0.065161
block_length = 0.839006
block = (
    cq.Workplane("XY")
    .rect(block_length, block_width)
    .extrude(block_height)
)

# Step 4: Position the rectangular block to be centered and slightly raised relative to the top surface of the cylinder
cylinder_center_x = 0
cylinder_center_y = 0
cylinder_top_z = height
block_center_x = cylinder_center_x
block_center_y = cylinder_center_y + 0.03258
block_center_z = cylinder_top_z + 0.03258
block = block.translate((block_center_x, block_center_y, block_center_z))

# Step 5: Combine the cylinder and the rectangular block into a single object
whistle_object = cylinder.union(block)

# Export the resulting object as an STL file
whistle_object.val().exportStl("Const.stl")