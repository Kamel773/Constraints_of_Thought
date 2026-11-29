import cadquery as cq
# Create the main cylinder
result = cq.Workplane("XY").cylinder(height=0.48649, radius=0.75)
# Cut the central through hole
result = result.workplane(centerOption="CenterOfMass").hole(0.243243243243244)
result.val().exportStl("MCTS_with_Const.stl")