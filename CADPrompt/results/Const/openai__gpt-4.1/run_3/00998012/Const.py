import cadquery as cq

# Step 1: Define base dimensions
base_length = 0.9375
base_width = 1.5
base_height = 0.375

# Step 2: Create and extrude the rectangular base
base = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Step 3: Define L-shape parameters
l_arm1_length = 0.234375  # vertical arm (Y direction)
l_arm1_height = 0.328125  # extrusion height (Z direction)
l_arm2_length = base_length  # horizontal arm (X direction)
l_arm2_width = 0.328125    # thickness of L arms (Y direction)

# Step 4: Create the L-shaped 2D profile as two rectangles
l_shape_2d = (
    cq.Workplane("XY")
    .moveTo(-(base_length/2) + l_arm2_length/2, base_width/2 - l_arm2_width/2)
    .rect(l_arm2_length, l_arm2_width)
    .moveTo(-(base_length/2) + l_arm2_width/2, base_width/2 - l_arm2_width/2 - l_arm1_length/2)
    .rect(l_arm2_width, l_arm1_length)
)

# Step 5: Extrude the L-shaped sketch upwards from the top face of the base
l_shape_solid = (
    base.faces(">Z").workplane()
    .rect(l_arm2_length, l_arm2_width)
    .moveTo(-(l_arm2_length/2 - l_arm2_width/2), -l_arm2_width/2 - l_arm1_length/2)
    .rect(l_arm2_width, l_arm1_length)
    .extrude(l_arm1_height)
)

# Step 6: Combine the base and the L-shaped solid
result = base.union(l_shape_solid)

# Step 7: Center the entire structure vertically by translating upward by half the base height
result = result.translate((0, 0, base_height/2))

# Export the final solid
result.val().exportStl("Const.stl")