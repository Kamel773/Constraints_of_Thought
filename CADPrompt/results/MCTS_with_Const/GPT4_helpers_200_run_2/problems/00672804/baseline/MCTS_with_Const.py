import cadquery as cq
# Step 1: Draw a square with side lengths of 1.5 units on the workplane
square_sketch = cq.Workplane("XY").rect(1.5, 1.5)
# Step 2: Extrude the sketched square to a height of 0.1125 units to create a 3D solid
solid = square_sketch.extrude(0.1125)
# Step 3: Verify the top face measures 1.5 x 1.5 (implicit by extrusion of the rectangle)
# Step 4: Create a small hole (diameter 0.15) in the center of the top face
result = solid.faces("+Z").workplane(centerOption="CenterOfBoundBox").hole(0.15)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")