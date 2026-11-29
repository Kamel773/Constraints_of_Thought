import cadquery as cq

# Parameters
length = 0.375      # diagonal 1
width = 0.11438     # diagonal 2
height = 0.75       # extrusion height

# The four vertices of the rhombus centered at (0,0)
p1 = (length/2, 0)
p2 = (0, width/2)
p3 = (-length/2, 0)
p4 = (0, -width/2)

# Create the 2D rhombus profile
rhombus = (
    cq.Workplane("XY")
    .polyline([p1, p2, p3, p4, p1])
    .close()
    .extrude(height)
)

# Export STL
rhombus.val().exportStl("ToT.stl")