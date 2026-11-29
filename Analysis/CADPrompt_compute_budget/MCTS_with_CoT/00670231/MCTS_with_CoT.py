import cadquery as cq
length = 0.9
width = 1.5
height = 0.75
hole_diameter = 0.45
offset = 0.075
hole_x = -offset
hole_y = 0
result = cq.Workplane("XY").rect(length, width).extrude(height)
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").transformed(offset=(hole_x, hole_y, 0)).hole(hole_diameter, depth=height)
result.val().exportStl("MCTS_with_CoT.stl")