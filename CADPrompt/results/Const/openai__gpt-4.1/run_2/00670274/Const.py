import cadquery as cq

# Step 1: Define main rectangle dimensions
length = 0.333015
width = 0.908225
height = 0.006055

# Step 2: Define cutout size (square cutouts)
cutout_length = 0.090822
cutout_width = 0.090822
cutout_depth = height

# Step 3-6: Calculate cutout positions (centered at each corner)
# In CadQuery, (0,0) is the center of the base
cutout_offsets = [
    # bottom-left
    (length/2 - cutout_length/2, width/2 - cutout_width/2),
    # bottom-right
    (-(length/2 - cutout_length/2), width/2 - cutout_width/2),
    # top-left
    (length/2 - cutout_length/2, -(width/2 - cutout_width/2)),
    # top-right
    (-(length/2 - cutout_length/2), -(width/2 - cutout_width/2))
]

# Step 1: Create the base rectangle
base = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Step 3-6: Create and combine all four cutouts
cutouts = cq.Workplane("XY")
for ox, oy in cutout_offsets:
    cutouts = cutouts.pushPoints([(ox, oy)]).box(cutout_length, cutout_width, cutout_depth, centered=(True, True, False))

# Step 7: Subtract the cutouts from the main rectangle
result = base.cut(cutouts)

# Export the result as STL
result.val().exportStl("Const.stl")