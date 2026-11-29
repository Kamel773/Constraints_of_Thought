import cadquery as cq

# Step 1: Define main rectangle dimensions
length = 0.333015
width = 0.908225
height = 0.006055

# Step 2: Define cutout dimensions
cutout_length = 0.090822
cutout_width = 0.090822
cutout_depth = height  # cutouts go through full height

# Step 3: Create the main rectangular base (centered at origin)
base = cq.Workplane("XY").box(length, width, height)

# Step 4: Calculate cutout positions (corners)
positions = [
    # bottom-left corner
    (-length/2 + cutout_length/2, -width/2 + cutout_width/2),
    # bottom-right corner
    (length/2 - cutout_length/2, -width/2 + cutout_width/2),
    # top-left corner
    (-length/2 + cutout_length/2, width/2 - cutout_width/2),
    # top-right corner
    (length/2 - cutout_length/2, width/2 - cutout_width/2)
]

# Step 5: Create all four cutouts as a single solid for subtraction
cutouts = cq.Workplane("XY")
for x, y in positions:
    cutouts = cutouts.union(
        cq.Workplane("XY")
          .transformed(offset=(x, y, 0))
          .box(cutout_length, cutout_width, cutout_depth, centered=(True, True, False))
    )

# Step 6: Subtract cutouts from base
final_object = base.cut(cutouts)

# Step 7: Export the result
final_object.val().exportStl("Const.stl")