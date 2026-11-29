import cadquery as cq
# Create the base rectangle: 0.75 (X), 0.5 (Y), extruded 0.75 (Z)
result = cq.Workplane("XY").box(0.75, 0.5, 0.75)
# Cut the central slot: 0.25 (X, length), 0.5 (Y, width), cut down 0.25 (Z)
# The slot is positioned in the middle, aligned to the top face
result = result.faces(">Z").workplane(centerOption="CenterOfMass").center(0, 0).rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl("MCTS_with_Const.stl")