import cadquery as cq

# Parameters
base_length = 0.95149
height = 0.15482
extrude_depth = 0.11183

# Calculate triangle points (isosceles, base on X-axis, centered at origin)
half_base = base_length / 2.0
# Vertices: left base, right base, apex
t1 = (-half_base, 0)
t2 = (half_base, 0)
t3 = (0, height)

# Sketch the triangle on the XY plane and extrude
result = (
    cq.Workplane("XY")
    .polyline([t1, t2, t3, t1])
    .close()
    .extrude(extrude_depth)
)

# The base is already flat on the XY plane by construction

# Export as STL
result.val().exportStl("MCTS.stl")