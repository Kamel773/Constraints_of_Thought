import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
diameter = 0.2625
rect = cq.Workplane('XY').rect(length, width).extrude(height)
circle = cq.Workplane('XY').center(length/2, width/2).circle(diameter/2).extrude(height)
result = rect.cut(circle)
result.val().exportStl("MCTS_with_CoT.stl")