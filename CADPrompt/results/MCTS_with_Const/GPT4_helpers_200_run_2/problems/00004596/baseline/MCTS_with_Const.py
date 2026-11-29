import cadquery as cq
outer_diameter = 0.75
inner_diameter = 0.3125
length = 1.5
result = cq.Workplane("XY").cylinder(length, outer_diameter / 2, direct=(1,0,0)).faces("<X").workplane(centerOption="CenterOfMass").hole(inner_diameter)
result.val().exportStl("MCTS_with_Const.stl")