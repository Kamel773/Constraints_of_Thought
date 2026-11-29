import cadquery as cq

# Step 1: Create the base cylinder (diameter 1.5, height 0.06)
base_diameter = 1.5
base_height = 0.06
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the second cylinder (diameter 0.75, height 0.375) centered on the base
second_diameter = 0.75
second_height = 0.375
second_cyl = (
    cq.Workplane("XY")
    .circle(second_diameter / 2)
    .extrude(second_height)
)

# Combine the two cylinders
result = base.union(second_cyl)

# Step 3: Cut a rectangle from the base cylinder
rect_length = 0.21   # along X
rect_width = 0.45    # along Y
rect_height = base_height + 0.01  # Slightly taller to ensure through cut
padding = 0.12

# The second cylinder is centered at (0, 0)
# The first cylinder has radius 0.75
# The rectangle is placed on the right side of the second cylinder, with 0.12 units padding from the edge of the base cylinder

# The X position of the rectangle (its left edge):
# left_edge = (base_diameter / 2) - padding - rect_length
# We'll center the rectangle in Y
rect_x = (base_diameter / 2) - padding - (rect_length / 2)
rect_y = 0
rect_z = base_height / 2

# Create cutting rectangle as a box
cut_box = (
    cq.Workplane("XY")
    .transformed(offset=(rect_x, rect_y, rect_z))
    .box(rect_length, rect_width, rect_height, centered=(True, True, True))
)

# Cut the rectangle from the result
final = result.cut(cut_box)

# Export to STL
final.val().exportStl("CoT.stl")