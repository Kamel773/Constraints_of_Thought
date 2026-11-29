import cadquery as cq
import math

# Triangle parameters
base_length = 0.150756  # Base of the triangle
height = 1.5            # Height from base to top vertex
extrude_height = 0.188445  # Extrusion height

# To get base angles close to 90°, the triangle should be tall and narrow
# Place base on X axis from (-base_length/2, 0) to (base_length/2, 0), apex at (0, height)
p1 = (-base_length/2, 0)
p2 = (base_length/2, 0)
p3 = (0, height)

# Create the triangle sketch on the XY plane
triangle = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p1])
    .close()
    .extrude(extrude_height)
)

# The triangle base is on the XY plane and the height extends along positive Y; extrusion is along Z
# No further positioning needed as base is already on XY, extrusion is along Z

# Export to STL
triangle.val().exportStl("MCTS.stl")