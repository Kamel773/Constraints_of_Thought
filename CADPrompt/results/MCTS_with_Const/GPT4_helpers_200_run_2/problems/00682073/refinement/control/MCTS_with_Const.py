import cadquery as cq
# Create the base block
result = cq.Workplane('XY').box(0.75, 0.5, 0.75)
# Cut the center slot to form the U-shape
# The slot: 0.25 (length, X), 0.5 (height, Z), cut down 0.25 (Y)
# The slot is centered in X and Z, and placed at the top edge of the block in +Y
result = result.faces('>Y').workplane(centerOption='CenterOfMass')\
    .center(0, 0).rect(0.25, 0.5).cutBlind(-0.25)
result.val().exportStl('MCTS_with_Const.stl')