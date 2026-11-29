import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
# Create outer horizontal cylinder
outer_cyl = cq.Workplane("YZ").circle(outer_diameter/2).extrude(length)
# Cut through-hole completely through the cylinder
result = outer_cyl.faces(">X").workplane(centerOption="CenterOfMass").hole(inner_diameter)
result.val().exportStl("MCTS_with_Const.stl")