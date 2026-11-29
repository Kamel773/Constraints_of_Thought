import cadquery as cq
height = 0.48649
outer_radius = 0.75
hole_diameter = 0.243243243243244
result = cq.Workplane("XY").circle(outer_radius).extrude(height).faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")