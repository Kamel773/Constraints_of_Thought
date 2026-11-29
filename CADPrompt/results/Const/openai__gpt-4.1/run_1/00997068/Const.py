import cadquery as cq

# Step 1: Define the main rectangular base dimensions
base_length = 0.00875
base_width = 0.74801
base_height = 0.03125

# Step 4: Define the cutout dimensions
cutout_width = 0.1625  # Should be approx 1/4 of base_length
cutout_height = 0.0125
# Step 5: Position of the cutout
cutout_left_edge_offset = 0.01875  # distance from left edge (along X)

# Step 2: Create the base rectangle sketch on the XY plane
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 6: Align the cutout (width along X, height along Y)
# Step 5 (continued): The cutout is at the bottom (Y = -base_width/2 + cutout_height/2)
cutout_center_x = -base_length/2 + cutout_left_edge_offset + cutout_width/2
cutout_center_y = -base_width/2 + cutout_height/2

# Step 8: Extrude the cutout through the full height of the base for subtraction
cutout = (
    cq.Workplane("XY")
    .center(cutout_center_x, cutout_center_y)
    .rect(cutout_width, cutout_height)
    .extrude(base_height)
)

# Step 9: Subtract the cutout from the base
result = base.cut(cutout)

# Export the result as STL
result.val().exportStl("Const.stl")