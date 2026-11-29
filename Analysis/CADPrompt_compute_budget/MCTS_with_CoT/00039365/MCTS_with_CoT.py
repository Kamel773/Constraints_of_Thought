import cadquery as cq
# Step 1: Sketch the parallelogram profile
parallelogram_pts = [
    (0.6147, 0),
    (1.500795, 0),
    (0.886095, 0.354438),
    (0, 0.354438)
]
result = cq.Workplane('XY').polyline(parallelogram_pts).close()
# Step 2: Extrude the parallelogram
height = 0.425326
result = result.extrude(height)
# Step 3: Define and position the centrally aligned square for the hole
parallelogram_min_x = 0
parallelogram_max_x = 1.500795
parallelogram_min_y = 0
parallelogram_max_y = 0.354438
parallelogram_center_x = (parallelogram_min_x + parallelogram_max_x) / 2
parallelogram_center_y = (parallelogram_min_y + parallelogram_max_y) / 2
square_width = 0.306589
square_height = 0.25874
square_center_x = parallelogram_center_x
square_center_y = parallelogram_center_y
# Cut the square hole through the solid
result = result.faces('>Z').workplane(centerOption='CenterOfBoundBox').center(square_center_x - (parallelogram_max_x - parallelogram_min_x)/2, square_center_y - (parallelogram_max_y - parallelogram_min_y)/2)
result = result.rect(square_width, square_height).cutBlind(-height)
result.val().exportStl("MCTS_with_CoT.stl")