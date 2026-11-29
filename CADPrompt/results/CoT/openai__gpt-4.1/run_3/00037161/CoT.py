import cadquery as cq

# Step 1: Create the main square solid
length = 1.5
width = 1.5
height = 0.0255
square = cq.Workplane('XY').box(length, width, height)

# Step 2: Create the central empty rectangle (cutout)
cutout_length = 0.12
cutout_width = 0.24
cutout_height = height

# Cutout is centered at origin
result = square.cut(
    cq.Workplane('XY').box(cutout_length, cutout_width, cutout_height)
)

# Step 3: Export to STL
result.val().exportStl("CoT.stl")