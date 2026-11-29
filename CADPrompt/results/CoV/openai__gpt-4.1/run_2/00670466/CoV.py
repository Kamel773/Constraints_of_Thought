import cadquery as cq

base = 0.150756
height = 1.5
thickness = 0.188445

# Define triangle vertices
v1 = (-base/2, 0)
v2 = (base/2, 0)
v3 = (0, height)
tri_pts = [v1, v2, v3]

# Use .close() after polyline to create a closed wire suitable for extrusion
result = (
    cq.Workplane('XY')
    .polyline(tri_pts)
    .close()
    .extrude(thickness)
)

result.val().exportStl('CoV.stl')