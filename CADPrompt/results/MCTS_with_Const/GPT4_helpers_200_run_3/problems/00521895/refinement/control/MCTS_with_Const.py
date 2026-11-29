import cadquery as cq
# Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75
prism = cq.Workplane('XY').box(length, width, height)
# Create a through hole (hollow cylinder) centered in the rectangle
hole_dia = 0.5
result = prism.faces('>Z').workplane(centerOption='CenterOfMass').hole(hole_dia)
result.val().exportStl("MCTS_with_Const.stl")