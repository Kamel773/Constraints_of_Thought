import cadquery as cq

# Step 1: Define dimensions for the base prism
length = 0.75
width = 0.28043
height = 0.02045

# Step 2: Define dimensions for the cut-out
cutout_length = 0.318403
cutout_width = 0.157741
cutout_height = height  # same as the base height
cutout_offset_y = 0.021963  # offset above the width midpoint

# Step 1: Create the base prism, centered at origin
base = (cq.Workplane("XY")
        .box(length, width, height, centered=True))

# Step 3: Calculate the position for the cut-out
cutout_center_x = 0  # Centered along length
cutout_center_y = cutout_offset_y  # Offset above width midpoint
cutout_center_z = 0  # bottom faces are aligned

# Step 2: Create the cut-out box
cutout = (cq.Workplane("XY")
          .box(cutout_length, cutout_width, cutout_height, centered=True)
          .translate((cutout_center_x, cutout_center_y, 0)))

# Step 4: Subtract the cut-out from the base
final_shape = base.cut(cutout)

# Step 5: Rotate the final part by -90 degrees around the x-axis
final_shape = final_shape.rotate((0, 0, 0), (1, 0, 0), -90)

# Step 6: Center the part at the origin
# Move the center of mass to (0,0,0)
def center_object(obj):
    com = obj.val().Center()
    return obj.translate((-com.x, -com.y, -com.z))

final_shape = center_object(final_shape)

# Export to STL
final_shape.val().exportStl("Const.stl")