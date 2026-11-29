import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
radius = diameter / 2.0
wp = cq.Workplane("XY")
rect = wp.rect(length, width).extrude(height)
circle_center_x = length / 2.0
circle_center_y = width / 2.0
result = rect.faces("<Z").workplane().moveTo(circle_center_x, circle_center_y).hole(diameter)
result.val().exportStl("MCTS_with_Const.stl")