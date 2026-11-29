import cadquery as cq
length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625
# Create base rectangle
workplane = cq.Workplane('XY')
rect = workplane.rect(length, width).extrude(height)
# Calculate hole center position from bottom left origin
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding
# Cut a through hole from the top face, all the way through
result = rect.faces('>Z').workplane(origin=(0,0,height/2)).pushPoints([(hole_x, hole_y)]).hole(hole_dia, height)
result.val().exportStl("MCTS_with_Const.stl")
