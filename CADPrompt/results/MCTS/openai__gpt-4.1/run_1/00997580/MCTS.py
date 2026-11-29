import cadquery as cq

# Dimensions
base_length = 1.125  # X direction
base_width = 1.5     # Y direction
base_height = 0.06   # Z direction
slot_length = 0.3825  # X direction
slot_width = 0.7575   # Y direction
slot_depth = 0.03     # Z direction

# Create base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(base_length, base_width)
    .extrude(base_height)
)

# Create slot on the top face - centered
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(slot_length, slot_width)
    .cutBlind(-slot_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")