import cadquery as cq
length = 0.668421
width = 0.334211
height = 0.668421
dia = 0.2625
rect_x = length
rect_y = width
circle_center_x = rect_x / 2
circle_center_y = rect_y / 2
solid = cq.Workplane('XY').rect(rect_x, rect_y).extrude(height)
solid = solid.faces('>Z').workplane(centerOption='CenterOfMass').moveTo(circle_center_x, circle_center_y).circle(dia / 2).cutThruAll()
solid.val().exportStl("MCTS_with_CoT.stl")