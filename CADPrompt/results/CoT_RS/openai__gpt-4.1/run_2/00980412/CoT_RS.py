import cadquery as cq

# Parameters
t_base = 0.037173   # base length
h_tri  = 0.759401   # height
thick  = 0.015931   # extrusion thickness
wall   = 0.005      # wall thickness of the rack (arbitrary, but less than half base)

# Outer right-angled triangle points (right angle at origin, base along X, height along Y)
outer_pts = [
    (0, 0),
    (t_base, 0),
    (0, h_tri),
    (0, 0)
]

# Inner triangle points (offset inwards by wall thickness)
# To offset a right triangle, shrink both base and height by wall thickness
inner_pts = [
    (wall, wall),
    (t_base - wall, wall),
    (wall, h_tri - wall),
    (wall, wall)
]

# Make sure the inner triangle is valid (both base and height larger than 2*wall)
assert t_base > 2*wall and h_tri > 2*wall, "Wall too thick for triangle size."

# Sketch the triangles and create the hollow profile
tri_sketch = (
    cq.Workplane("XY")
    .polyline(outer_pts).close()
    .polyline(inner_pts).close()
)

# Extrude the profile
rack = tri_sketch.extrude(thick)

# Export as STL
rack.val().exportStl("CoT_RS.stl")
