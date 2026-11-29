import cadquery as cq

# Parameters
g_outer = 1.5
padding = 0.17649
g_inner = g_outer - 2 * padding
height = 0.00265

# 1. Sketch outer square
result = (
    cq.Workplane("XY")
    .rect(g_outer, g_outer)
)

# 2. Sketch inner square (hole)
result = (
    result
    .rect(g_inner, g_inner)
    .extrude(height)
)

# 3. Cut inner square to create frame
# By default, the second rect creates a wire for a cutout during extrusion

# Export to STL
result.val().exportStl("MCTS.stl")