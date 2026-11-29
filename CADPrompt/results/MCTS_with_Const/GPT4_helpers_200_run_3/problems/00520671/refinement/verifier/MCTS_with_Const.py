import cadquery as cq

# Parameters
base_diameter = 1.5
base_height = 0.06
second_diameter = 0.75
second_height = 0.375
padding = 0.12
rect_length = 0.21  # along X (radial direction)
rect_width = 0.45   # along Y (tangential direction)
rect_cut_height = base_height + 0.01  # slightly more than base to ensure full cut

# Create base cylinder
base = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Create second (central) cylinder
second = cq.Workplane("XY").circle(second_diameter/2).extrude(second_height)

# Combine base and central cylinder
model = base.union(second)

# Compute rectangle center X position
# Right side: positive X direction, inside base, outside second
base_radius = base_diameter / 2
rect_center_x = (base_radius - padding) - (rect_length / 2)
rect_center_y = 0  # Centered in Y
rect_z_offset = -0.01  # Slightly below base to ensure full cut

# Create rectangular cutout
cutout = (
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(rect_cut_height)
    .translate((0, 0, rect_z_offset))
)

# Cut rectangle from model
result = model.cut(cutout)

# Export
result.val().exportStl("MCTS_with_Const.stl")
