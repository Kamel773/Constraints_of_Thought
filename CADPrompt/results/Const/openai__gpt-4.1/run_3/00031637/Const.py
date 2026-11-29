import cadquery as cq

# Step 1: Define main base dimensions
length = 1.05964
width = 0.56859
height = 0.26362

# Step 2: Define cut-out dimensions
cut_length = length / 4  # 0.26491
cut_width = width        # 0.56859
cut_height = height * 3 / 4  # 0.197715

# Step 3: Create main base prism
base = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(False, False, False))
)

# Step 4: Create cut-out prism
cutout = (
    cq.Workplane("XY")
    .box(cut_length, cut_width, cut_height, centered=(False, False, False))
)

# Step 5: Position cut-out on the rightmost end, flush with top and sides
# The base is at (0,0,0) in its lower-left-bottom corner
# Cutout should be at:
#   X: base maxX - cutout length = length - cut_length
#   Y: 0 (flush with minY)
#   Z: height - cut_height (flush with top)
cutout = cutout.translate((length - cut_length, 0, height - cut_height))

# Step 6: Subtract cutout from base
result = base.cut(cutout)

# Export as STL
result.val().exportStl("Const.stl")