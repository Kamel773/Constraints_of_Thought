import cadquery as cq

# Parameters
base_diameter = 1.5
base_height = 0.06
second_diameter = 0.75
second_height = 0.375
cut_length = 0.21
cut_width = 0.45
cut_padding = 0.12

# Base cylinder
base = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)

# Second cylinder, centered on top of base
second = (
    cq.Workplane('XY')
    .circle(second_diameter / 2)
    .extrude(second_height)
    .translate((0, 0, base_height))
)

model = base.union(second)

# Calculate cut rectangle center position
base_radius = base_diameter / 2
# Padding is from base edge, so from center:
cut_center_x = base_radius - (cut_padding + cut_length / 2)
cut_center_y = 0
# Rectangle should cut through entire height of both cylinders
cut_height = base_height + second_height
cut_center_z = cut_height / 2

# Make rectangle for cut
cut_box = (
    cq.Workplane('XY')
    .center(cut_center_x, cut_center_y)
    .rect(cut_length, cut_width)
    .extrude(cut_height)
    .translate((0, 0, 0))
)

# Subtract cut
result = model.cut(cut_box)

result.val().exportStl("MCTS_with_Const.stl")
