import cadquery as cq

# Parameters
g_base = 0.20312  # base length
h_height = 0.20312  # height
extrude_height = 0.75  # extrusion height

# Create right triangle in the XY plane
triangle_pts = [
    (0, 0),
    (g_base, 0),
    (0, h_height)
]

result = (
    cq.Workplane("XY")
    .polyline(triangle_pts)
    .close()
    .extrude(extrude_height)
    .rotate((0,0,0), (0,1,0), -90)
)

# Export to STL
result.val().exportStl("CoT.stl")
