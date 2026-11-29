import cadquery as cq
import math

# Parameters
length = 0.375      # Distance between two opposite acute vertices
width = 0.11438     # Distance between two opposite obtuse vertices
height = 0.75       # Extrusion height

# Calculating the four vertices of the rhombus centered at the origin
# The rhombus is aligned so the longer diagonal is along X, the shorter along Y
p1 = ( length / 2, 0 )            # Right vertex
p2 = ( 0, width / 2 )             # Top vertex
p3 = ( -length / 2, 0 )           # Left vertex
p4 = ( 0, -width / 2 )            # Bottom vertex

rhombus_points = [p1, p2, p3, p4]

# Create the 2D profile
profile = cq.Workplane("XY").polyline(rhombus_points).close()

# Extrude to make the 3D solid
solid = profile.extrude(height)

# Export to STL
solid.val().exportStl("Const.stl")