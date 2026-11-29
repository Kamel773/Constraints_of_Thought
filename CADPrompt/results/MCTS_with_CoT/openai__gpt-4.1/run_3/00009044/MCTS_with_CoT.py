import cadquery as cq
cylinder_diameter = 1.5
cylinder_height = 0.375
hole_diameter = 0.237219
result = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)
result.val().exportStl("MCTS_with_CoT.stl")