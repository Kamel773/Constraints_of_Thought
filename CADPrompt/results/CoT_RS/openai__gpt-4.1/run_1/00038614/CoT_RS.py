import cadquery as cq

# Parameters
g_outer = 1.5           # Outer length and width
padding = 0.17649       # Padding (frame thickness)
height = 0.00265        # Extrusion height

g_inner = g_outer - 2 * padding  # Inner square size

# Create the outer square frame
result = (
    cq.Workplane("XY")
    .rect(g_outer, g_outer)
    .rect(g_inner, g_inner)
    .extrude(height)
)

# Export as STL
result.val().exportStl("CoT_RS.stl")