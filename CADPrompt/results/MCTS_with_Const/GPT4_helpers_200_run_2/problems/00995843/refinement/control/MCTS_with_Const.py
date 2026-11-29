import cadquery as cq
base_diameter = 0.567213
base_height = 0.5625
upper_diameter = 0.266022
upper_height = 0.1875
result = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)
result = result.faces("+Z").workplane(centerOption="CenterOfMass").circle(upper_diameter / 2).extrude(upper_height)
result.val().exportStl("MCTS_with_Const.stl")