import cadquery as cq

# Dimensions
base_diameter = 1.5
base_height = 0.06
second_diameter = 0.75
second_height = 0.375
rect_length = 0.21  # along X (length is the short edge)
rect_width = 0.45   # along Y
rect_cutout_height = base_height + 0.02  # ensure it cuts fully through base
padding = 0.12

# Create base cylinder
base = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Create second cylinder on top of base
second = cq.Workplane("XY").circle(second_diameter/2).extrude(second_height)

# Combine cylinders
model = base.union(second)

# Calculate X position for rectangle cutout (right side, padding from outer edge)
base_radius = base_diameter / 2
rect_center_x = (base_radius - padding) - (rect_length / 2)
rect_center_y = 0
rect_z = base_height/2  # center rectangle vertically on the base

# Rectangle cutout: ensure it cuts through base, but not the top of the second cylinder
cutout = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_cutout_height)
    .translate((0, 0, base_height/2 - rect_cutout_height/2))
)

# Cut the rectangle from the model
result = model.cut(cutout)

# Export final model
result.val().exportStl("MCTS_with_Const.stl")
