import cadquery as cq
# Create the main cylinder with height 0.375 units and diameter 1.5 units
result = cq.Workplane("XY").circle(1.5/2).extrude(0.375)
# Cut a centered circular hole through the cylinder with diameter 0.237219 units
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(0.237219, 0.375)
result.val().exportStl("MCTS_with_Const.stl")