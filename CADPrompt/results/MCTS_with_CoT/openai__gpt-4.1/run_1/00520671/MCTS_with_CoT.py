import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 1.5
base_height = 0.06
base = cq.Workplane('XY').circle(base_diameter/2).extrude(base_height)

# Step 2: Create the central raised cylinder
center_diameter = 0.75
center_height = 0.375
center_cyl = (
    cq.Workplane('XY')
    .circle(center_diameter/2)
    .extrude(center_height)
    .translate((0, 0, base_height))
)

# Combine base and central cylinder
model = base.union(center_cyl)

# Step 3: Cut rectangle from base cylinder
rect_length = 0.21  # along X
rect_width = 0.45   # along Y
rect_height = base_height + 0.01  # ensure full cut through base

padding = 0.12
base_radius = base_diameter/2
center_radius = center_diameter/2

# X position: right side, measured from center
# The rectangle's outer edge must be padding away from outer edge of base
# So its center is at:
# x = (base_radius - padding) - (rect_length/2)
rect_center_x = (base_radius - padding) - (rect_length/2)
rect_center_y = 0
rect_center_z = rect_height/2

cut_rect = (
    cq.Workplane('XY')
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_height)
)

# Subtract the rectangle from the model
final = model.cut(cut_rect)

final.val().exportStl("MCTS_with_CoT.stl")