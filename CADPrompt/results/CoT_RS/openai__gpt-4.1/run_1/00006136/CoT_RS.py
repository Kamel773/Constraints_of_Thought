import cadquery as cq

# Parameters
g_base = 1.04094  # base length
h_height = 0.465517  # height
extrude_depth = 0.75  # extrusion depth

# Define the right triangle in the XY plane, origin at (0,0)
triangle = (
    cq.Workplane("XY")
    .polyline([(0, 0), (g_base, 0), (0, h_height), (0, 0)])
    .close()
    .extrude(extrude_depth)
)

# Export the result as STL
triangle.val().exportStl("CoT_RS.stl")
