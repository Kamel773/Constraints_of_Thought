import cadquery as cq
# Draw a circle with a diameter of 1.5 units on the base plane
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.113636)
# Cut a centered hole with a diameter of 0.738636 units through the entire height
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.738636)
result.val().exportStl("MCTS_with_Const.stl")