import cadquery as cq

# Parameters
g_base = 0.037173   # base length
h_height = 0.759401 # height
thickness = 0.015931 # extrusion thickness
wall = 0.015        # wall thickness (arbitrary, less than base)

# Points for outer right triangle (right angle at (0,0))
pt0 = (0, 0)
pt1 = (g_base, 0)
pt2 = (0, h_height)

# Offset inwards to get inner triangle
# For a right triangle at origin, offsetting both legs by wall thickness
pt0i = (wall, wall)
pt1i = (g_base - wall, wall)
pt2i = (wall, h_height - wall)

# Create the 2D sketch, hollow right triangle
result = (
    cq.Workplane("XY")
    .polyline([pt0, pt1, pt2, pt0])
    .close()
    .polyline([pt0i, pt1i, pt2i, pt0i])
    .close()
    .extrude(thickness)
)

# Export as STL
result.val().exportStl("ToT.stl")