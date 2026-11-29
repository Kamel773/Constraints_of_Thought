import cadquery as cq

# Parameters
outer_length = 1.5
outer_width = 1.5
inside_padding = 0.17649
extrusion_height = 0.00265

# Step 1: Define the outer square base and extrude it
outer_square = cq.Workplane("XY").rect(outer_length, outer_width).extrude(extrusion_height)

# Step 2: Calculate the inner square size
inner_length = outer_length - 2 * inside_padding
inner_width = outer_width - 2 * inside_padding

# Step 3: Create the inner square cutout (centered) and extrude it
cutout = cq.Workplane("XY").rect(inner_length, inner_width).extrude(extrusion_height)

# Step 4: Subtract the inner cutout from the outer square to form the frame
frame_3d = outer_square.cut(cutout)

# Export as STL
frame_3d.val().exportStl("Const.stl")