import cadquery as cq

# Dimensions in meters
outer_length = 0.06
outer_width = 0.06
height = 0.75
padding = 0.0045
inner_length = outer_length - 2 * padding  # 0.051
inner_width = outer_width - 2 * padding    # 0.051

# Sketch outer rectangle
pipe = (
    cq.Workplane("XY")
    .rect(outer_length, outer_width)
    # Sketch inner rectangle centered within outer, and cut it out
    .rect(inner_length, inner_width)
    .extrude(height)
)

# Export to STL
pipe.val().exportStl("MCTS.stl")