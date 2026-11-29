import cadquery as cq

# Dimensions
length = 1.125          # X-axis (horizontal, "length")
width = 1.5             # Y-axis (vertical, "width")
height = 0.039474       # Z-axis (thickness)
hole_dia = 0.059211
inset_x = 0.108553      # Inset from left edge (X)
inset_y = 0.098684      # Inset from top/bottom edge (Y)

# Start a new workplane on the XY plane, centered at (0,0)
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate hole centers, rectangle is centered at (0,0)
hole_x = -length/2 + inset_x
hole_top_y = width/2 - inset_y
hole_bot_y = -width/2 + inset_y

# Add two holes (through all)
result = (
    result
    .faces('>Z')
    .workplane()  # removed centerOption argument (default is 'center')
    .pushPoints([
        (hole_x, hole_top_y),
        (hole_x, hole_bot_y)
    ])
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")