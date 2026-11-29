import cadquery as cq

# Parameters
base_diameter = 1.5
base_height = 0.06
second_diameter = 0.75
second_height = 0.375
rect_length = 0.21
rect_width = 0.45
pad_from_edge = 0.12

# Base cylinder
result = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Second cylinder (concentric, on top)
result = result.union(
    cq.Workplane("XY")
    .circle(second_diameter/2)
    .extrude(second_height)
    .translate((0, 0, base_height))
)

# Rectangle cutout positioning (right side of inner cylinder, padding from edge)
# The rectangle's center X position is:
# X = (second_diameter/2) + pad_from_edge + (rect_length/2)
rect_center_x = (second_diameter/2) + pad_from_edge + (rect_length/2)
rect_center_y = 0
rect_center_z = base_height/2

# Cut rectangle through the base cylinder
result = result.cut(
    cq.Workplane("XY")
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width)
    .extrude(base_height*2, both=True)
)

result.val().exportStl("MCTS_with_Const.stl")