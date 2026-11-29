import cadquery as cq
# Step 1: Create the base rectangle and extrude
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Step 2: Sketch the smaller rectangle on the top face, centered
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').rect(upper_length, upper_width)
# Step 3: Extrude the smaller rectangle upward to form the upper tier
result = result.extrude(upper_height)
# Export the final solid
result.val().exportStl("MCTS_with_CoT.stl")