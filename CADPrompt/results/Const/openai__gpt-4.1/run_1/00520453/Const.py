import cadquery as cq

# Parameters
base_length = 0.95149  # length of the base of the triangle
height = 0.15482       # height from base to apex
extrude_depth = 0.11183

# Calculate triangle vertices
# Place base along X axis, centered at (0,0,0), apex above base on Y axis
half_base = base_length / 2

# Vertices: left base, right base, apex
t0 = (-half_base, 0)             # left base vertex
t1 = (half_base, 0)              # right base vertex
t2 = (0, height)                 # apex vertex

# Create the triangle profile
triangle_wire = (
    cq.Workplane("XY")
    .polyline([t0, t1, t2, t0])  # close the triangle
    .close()                     # close the wire explicitly
)

# Extrude the triangle to form a 3D solid
result = triangle_wire.extrude(extrude_depth)

# Export the solid
result.val().exportStl("Const.stl")