import cadquery as cq
# Step 1: Create a 1.5 by 1.5 unit square sketch
square = cq.Workplane('XY').rect(1.5, 1.5)
# Step 2: Extrude the square sketch to a height of 0.1125 units
solid = square.extrude(0.1125)
# Step 3: Verify top face size (implicit in cadquery's modeling process)
# Step 4: Create a very small hole (0.15 diameter) in the center
result = solid.faces('>Z').workplane(centerOption='CenterOfMass').hole(0.15)
result.val().exportStl("MCTS_with_Const.stl")