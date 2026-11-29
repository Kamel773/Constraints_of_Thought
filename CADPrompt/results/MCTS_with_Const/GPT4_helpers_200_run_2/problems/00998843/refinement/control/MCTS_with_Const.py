import cadquery as cq

base_length = 0.5
base_width = 0.75
base_height = 0.15
upper_length = 0.5
upper_width = 0.35
upper_height = 0.15
hole_diameter = 0.2

y_offset = -(base_width / 2 - upper_width / 2)

result = cq.Workplane("XY").box(base_length, base_width, base_height)
result = result.faces(">Z").workplane().transformed(offset=(0, y_offset, 0)).box(upper_length, upper_width, upper_height)

hole_depth = base_height + upper_height
hole_z = base_height + upper_height / 2
# The hole must go through both blocks, centered on the upper block
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, hole_depth)

bb = result.val().BoundingBox()
center_x = (bb.xmax + bb.xmin) / 2
center_y = (bb.ymax + bb.ymin) / 2
center_z = (bb.zmax + bb.zmin) / 2
result = result.translate((-center_x, -center_y, -center_z))

result.val().exportStl("MCTS_with_Const.stl")
