import cadquery as cq

cyl_height = 0.375
cyl_diameter = 1.5
hole_diameter = 0.237219

result = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)
result = result.faces(">Z").workplane(centerOption="CenterOfMass").hole(hole_diameter, cyl_height)

result.val().exportStl("MCTS_with_Const.stl")