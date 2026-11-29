import cadquery as cq

# Parameters
d1 = 1.5  # diameter of first cylinder
h1 = 0.06  # height of first cylinder
d2 = 0.75  # diameter of second cylinder
h2 = 0.375  # height of second cylinder
rect_len = 0.21  # length of rectangle (along X)
rect_wid = 0.45   # width of rectangle (along Y)
pad = 0.12  # padding from edge of first cylinder

# Step 1: Create the base cylinder
base = cq.Workplane("XY").circle(d1/2).extrude(h1)

# Step 2: Create the second cylinder (centered)
second_cyl = cq.Workplane("XY").circle(d2/2).extrude(h2)

# Combine the cylinders
combined = base.union(second_cyl)

# Step 3: Cut off a rectangle from the base cylinder
# Calculate the X position of the rectangle center:
# The rectangle's right edge should be pad away from the outer edge.
radius1 = d1/2
right_edge_x = radius1 - pad
rect_center_x = right_edge_x - rect_len/2
# The rectangle is centered in Y, and tall enough to cut the base

# Place rectangle on the right side, extrude beyond height
rect_cut = (
    cq.Workplane("XY")
    .center(rect_center_x, 0)
    .rect(rect_len, rect_wid)
    .extrude(h1*2)  # make sure it cuts all the way
)

# Cut the rectangle from the combined solid
final = combined.cut(rect_cut)

# Export
final.val().exportStl("CoT.stl")
