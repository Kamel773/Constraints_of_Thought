import cadquery as cq
length = 0.75
width = 0.4
height = 0.2375
hole_diameter = 0.11875
# Create rectangular block
result = cq.Workplane("XY").rect(length, width).extrude(height)
# Cut center hole
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)
# Export
result.val().exportStl("MCTS_with_Const.stl")