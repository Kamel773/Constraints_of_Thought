import cadquery as cq

# Parameters
t_base = 0.150756      # Length of base
height = 1.5           # Height from base to top vertex
extrude_height = 0.188445

# Compute triangle points for an isosceles triangle with base angles near 90 degrees
# Place base on XY plane, centered at the origin
base_y = -height / 2
pt1 = (-t_base / 2, base_y)
pt2 = ( t_base / 2, base_y)
pt3 = (0, height / 2)

# Create the triangle sketch and extrude
result = (
    cq.Workplane("XY")
    .polyline([pt1, pt2, pt3, pt1])
    .close()
    .extrude(extrude_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")