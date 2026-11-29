import cadquery as cq

# Parameters
extrude_length = 0.75
mid_length = 0.234841
bottom_length = 0.11742
mid_height = 0.280088  # Not directly used, but provided for context
top_height = 0.204477
bottom_height = 0.279461
mid_shift = 0.004644
bottom_shift = 0.002349

# Define the five vertices of the irregular pentagon, CCW starting from the top vertex
top_vertex = (0, top_height)  # Top vertex
middle_left_vertex = (-mid_length/2 + mid_shift, 0)
bottom_left_vertex = (-bottom_length/2 + bottom_shift, -bottom_height)
bottom_right_vertex = (bottom_length/2 + bottom_shift, -bottom_height)
middle_right_vertex = (mid_length/2 + mid_shift, 0)

pentagon_points = [
    top_vertex,
    middle_left_vertex,
    bottom_left_vertex,
    bottom_right_vertex,
    middle_right_vertex
]

# Sketch the pentagon on the XY plane and extrude
result = (
    cq.Workplane("XY")
    .polyline(pentagon_points)
    .close()
    .extrude(extrude_length)
)

# The pentagon is already aligned so that its base lies flat on the XY plane and the top vertex points in the +Y direction

# Export to STL
result.val().exportStl("MCTS.stl")