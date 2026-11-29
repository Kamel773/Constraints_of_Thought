import cadquery as cq

# Dimensions
length = 0.0625    # Long edge of rectangles
width = 0.75       # Short edge of rectangles
height = 0.0034    # Thickness

# First rectangle (floor)
floor = cq.Workplane("XY").box(length, width, height)

# Second rectangle (wall), positioned to be perpendicular to the first, sharing the long edge
# Place it so that its bottom edge touches the top face of the floor, and its long edge aligns with the long edge of the floor
# The wall is standing up from the floor's edge at y = -width/2
wall = (
    cq.Workplane("XY")
    .transformed(offset=(0, -width/2 + height/2, height/2), rotate=(90, 0, 0))
    .box(length, width, height)
)

# Combine the two
assembly = floor.union(wall)

# Export as STL
assembly.val().exportStl("ToT.stl")