import cadquery as cq
# Create the rectangular prism
result = cq.Workplane("XY").box(1, 0.75, 0.75)
# Cut a cylindrical hole through the center
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(0.5, 0.75)
result.val().exportStl("MCTS_with_Const.stl")