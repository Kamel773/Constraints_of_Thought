import cadquery as cq
result = cq.Workplane("XY").circle(0.75).extrude(0.48649)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.243243243243244)
result.val().exportStl("MCTS_with_CoT.stl")