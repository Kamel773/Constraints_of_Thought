import cadquery as cq
# Step 1: Create a 2D rectangle sketch with dimensions 0.75 x 0.1875 units
result = cq.Workplane("XY").rect(0.75, 0.1875)
# Step 2: Extrude the rectangle to a height of 0.00391 units
result = result.extrude(0.00391)
# Step 3: Create a circular hole with diameter 0.12512 units at the center of the top face
result = result.faces(">Z").workplane(centerOption="CenterOfBoundBox").hole(0.12512)
result.val().exportStl("MCTS_with_CoT.stl")