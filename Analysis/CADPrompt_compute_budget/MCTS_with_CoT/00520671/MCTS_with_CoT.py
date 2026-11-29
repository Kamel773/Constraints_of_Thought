import cadquery as cq
# Step 1: Create main base cylinder
d_base = 1.5
h_base = 0.06
base = cq.Workplane('XY').circle(d_base/2).extrude(h_base)
# Step 2: Create central cylinder
d_central = 0.75
h_central = 0.375
central = cq.Workplane('XY').circle(d_central/2).extrude(h_central)
# Combine base and central cylinder
result = base.union(central)
# Step 3: Cut rectangle from main cylinder
rect_length = 0.21  # along X (radial direction)
rect_width = 0.45   # along Y (tangential direction)
rect_height = h_base + 0.01  # ensure it cuts through base, a bit taller to guarantee cut
padding = 0.12
# The rectangle is placed on the right side (positive X), with its left face at d_base/2 - padding - rect_length
x_left = (d_base/2) - padding - rect_length
x_center = x_left + rect_length/2
# Center the rectangle in Y (vertical plane)
y_center = 0
z_center = h_base/2
cut_box = cq.Workplane('XY').center(x_center, y_center).box(rect_length, rect_width, rect_height, centered=(True, True, True)).translate((0, 0, z_center - rect_height/2))
# Cut the rectangle from the base (not the central cylinder, as described)
result = result.cut(cut_box)
result.val().exportStl("MCTS_with_CoT.stl")