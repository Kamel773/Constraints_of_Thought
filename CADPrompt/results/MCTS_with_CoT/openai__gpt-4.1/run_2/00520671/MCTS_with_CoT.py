import cadquery as cq

# Step 1: Create base cylinder
d_base = 1.5
h_base = 0.06
result = cq.Workplane('XY').circle(d_base/2).extrude(h_base)

# Step 2: Add central cylinder
d_central = 0.75
h_central = 0.375
central_cyl = cq.Workplane('XY').circle(d_central/2).extrude(h_central)
result = result.union(central_cyl)

# Step 3: Subtract rectangle from base
rect_length = 0.21
rect_width = 0.45
rect_height = h_base + 0.01  # slightly higher to ensure cut through base
padding = 0.12

# X position: right side, so from center to right edge is d_base/2
# Rectangle's right face is at d_base/2 - padding
# So center of rectangle in X: (d_base/2 - padding) - rect_length/2
x_rect = (d_base/2 - padding) - rect_length/2
# Centered in Y
y_rect = 0
# Z position: at base
z_rect = h_base/2

rect = (
    cq.Workplane('XY')
    .center(x_rect, y_rect)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)
result = result.cut(rect)

result.val().exportStl("MCTS_with_CoT.stl")