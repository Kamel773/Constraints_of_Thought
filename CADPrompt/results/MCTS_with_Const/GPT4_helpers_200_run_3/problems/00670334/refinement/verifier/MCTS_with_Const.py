import cadquery as cq
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875
result = cq.Workplane("XY").rect(length, width).extrude(height)
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")