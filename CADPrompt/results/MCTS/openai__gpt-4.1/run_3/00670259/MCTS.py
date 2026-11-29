import cadquery as cq

# Parameters
outer_length = 0.06      # meters
outer_width = 0.06       # meters
height = 0.75            # meters
padding = 0.0045         # meters
inner_length = outer_length - 2 * padding  # 0.051
inner_width = outer_width - 2 * padding    # 0.051

# 1. Sketch outer rectangle
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    .extrude(height)
)

# 2. Sketch inner rectangle on top face and cut through
pipe = (
    pipe
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .rect(inner_length, inner_width)
    .cutBlind(-height)
)

# Export to STL
pipe.val().exportStl("MCTS.stl")