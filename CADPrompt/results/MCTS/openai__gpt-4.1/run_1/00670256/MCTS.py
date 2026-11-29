import cadquery as cq

# Parameters
outer_len = 0.1875  # Outer length
outer_wid = 0.1875  # Outer width
height = 0.75       # Extrusion height
pad = 0.014063      # Padding on all sides

# Calculate inner dimensions
inner_len = outer_len - 2 * pad
inner_wid = outer_wid - 2 * pad

# Start modeling
pipe = (
    cq.Workplane("XY")
    .rect(outer_len, outer_wid)
    .extrude(height)
    .faces(">Z")
    .workplane()
    .rect(inner_len, inner_wid)
    .cutBlind(-height)
    .rotate((1, 0, 0), (0, 0, 0), 90)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")