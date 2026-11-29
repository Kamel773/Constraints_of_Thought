import cadquery as cq
cyl_diameter = 1.27949
cyl_height = 1.0
rect_length = 0.787604
rect_width = 0.506095
# Create the cylinder
result = cq.Workplane('XY').circle(cyl_diameter / 2).extrude(cyl_height)
# Cut the centered rectangular hole
result = result.cut(
    cq.Workplane('XY').center(0, 0).rect(rect_length, rect_width).extrude(cyl_height + 0.2)
)
result.val().exportStl('MCTS_with_Const.stl')