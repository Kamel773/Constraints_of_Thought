import cadquery as cq
# Draw a square sketch with sides of 1.5 units each
result = cq.Workplane("XY").rect(1.5, 1.5).extrude(0.1125)
# Cut a hole with a diameter of 0.15 units through the center
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(0.15)
result.val().exportStl("MCTS_with_Const.stl")