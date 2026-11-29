import cadquery as cq
# Step 1: Draw a square sketch with sides of 1.5 units centered on the origin
square_sketch = cq.Workplane('XY').rect(1.5, 1.5, forConstruction=False)
# Step 2: Extrude the square sketch to a height of 0.1125 units to create a solid block
block = square_sketch.extrude(0.1125)
# Step 3: Create a very small hole (diameter 0.15 units) in the center of the top face
result = block.faces('>Z').workplane(centerOption="CenterOfMass").hole(0.15)
# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")