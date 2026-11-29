import cadquery as cq
# Create base rectangle and extrude
result = cq.Workplane("XY").rect(0.75, 0.4).extrude(0.2375)
# Cut centered circular hole
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(0.11875)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")