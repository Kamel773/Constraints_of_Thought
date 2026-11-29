import cadquery as cq

# Step 1: Sketch main rectangle on XY plane
main_length = 1.05
main_width = 0.375
main_height = 0.9

groove_length = 0.6
groove_width = 0.15
groove_height = 0.9

# Create the main body
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .extrude(main_height)
)

# Left groove: attach to the left (negative X) face, centered vertically
result = (
    result
    .faces("<X")  # Use '<X' to select the min X face
    .workplane(centerOption="CenterOfBoundBox")
    .rect(groove_width, groove_height)  # swap width/height for correct groove orientation
    .cutBlind(-groove_length)
)

# Right groove: attach to the right (positive X) face, centered vertically
result = (
    result
    .faces(">X")  # Use '>X' to select the max X face
    .workplane(centerOption="CenterOfBoundBox")
    .rect(groove_width, groove_height)  # swap width/height for correct groove orientation
    .cutBlind(-groove_length)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")