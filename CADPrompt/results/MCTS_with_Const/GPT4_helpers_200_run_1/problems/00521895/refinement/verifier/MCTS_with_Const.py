import cadquery as cq
# Create rectangular prism
result = cq.Workplane('XY').box(1, 0.75, 0.75)
# Cut a through hole (cylinder) centered on box
result = result.faces('>Z').workplane(centerOption='CenterOfMass').hole(0.5, 0.75)
result.val().exportStl('MCTS_with_Const.stl')