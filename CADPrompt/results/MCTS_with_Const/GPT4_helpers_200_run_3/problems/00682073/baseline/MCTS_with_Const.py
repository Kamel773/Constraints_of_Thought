import cadquery as cq
# Create base block
result = cq.Workplane("XY").box(0.75, 0.5, 0.75)
# Cut central slot to form 'U' shape
slot_length = 0.25
slot_height = 0.25
slot_width = 0.5
# The top face is at Z = +0.75/2 = 0.375, so position the slot to start at this face and cut downward
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0, 0).rect(slot_length, slot_width).cutBlind(-slot_height)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")