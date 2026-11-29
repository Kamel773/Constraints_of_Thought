import cadquery as cq

base_diameter = 1.5
base_height = 0.06
second_diameter = 0.75
second_height = 0.375
cut_length = 0.21
cut_width = 0.45
cut_padding = 0.12

base = cq.Workplane('XY').circle(base_diameter / 2).extrude(base_height)
second = cq.Workplane('XY').circle(second_diameter / 2).extrude(second_height)
model = base.union(second)

base_radius = base_diameter / 2
cut_center_x = base_radius - cut_padding - cut_length / 2
cut_center_y = 0
cut_height = base_height + second_height
cut_center_z = cut_height / 2

cut_box = cq.Workplane('XY').center(cut_center_x, cut_center_y).rect(cut_length, cut_width).extrude(cut_height).translate((0, 0, cut_center_z - cut_height / 2))

result = model.cut(cut_box)
result.val().exportStl("MCTS_with_Const.stl")
