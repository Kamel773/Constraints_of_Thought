import cadquery as cq
# Create the cylinder
cylinder_height = 0.468766
cylinder_diameter = 1.31858
cyl = cq.Workplane('XY').circle(cylinder_diameter / 2).extrude(cylinder_height)
# Create the rectangular prism (box)
box_length = 1.5
box_width = 0.1875
box_height = 0.075
# The box should sit on top of the cylinder, centered horizontally
box_z = cylinder_height / 2 + box_height / 2
box = cq.Workplane('XY').box(box_length, box_width, box_height).translate((0, 0, box_z))
# Union the box onto the cylinder
result = cyl.union(box)
result.val().exportStl("MCTS_with_Const.stl")