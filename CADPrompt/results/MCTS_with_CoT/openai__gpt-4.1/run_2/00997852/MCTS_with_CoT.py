import cadquery as cq
# Step 1: Create the rectangular base
base_length = 1.5
base_width = 0.153061
base_height = 0.918367
result = cq.Workplane('XY').box(base_length, base_width, base_height)
# Step 2: On top, center and sketch the smaller rectangle
upper_length = 1.43878
upper_width = 0.841837
upper_height = 0.229592
result = result.workplane(offset=base_height).center(0, 0).rect(upper_length, upper_width)
# Step 3: Extrude the smaller rectangle upwards
result = result.extrude(upper_height)
result.val().exportStl("MCTS_with_CoT.stl")