import cadquery as cq

# Dimensions
length = 0.0625  # along X
width = 0.75    # along Y
height = 0.0034 # along Z

# Create the first rectangle (floor) in the XY plane
floor = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Create the second rectangle (wall) in the YZ plane, standing at the edge of the floor
# The wall's lower elongated edge coincides with the floor's long edge
wall = (
    cq.Workplane("XY")
    .transformed(rotate=(0, 90, 0))  # rotate to YZ plane
    .workplane(offset=length/2)      # move to the positive X edge of the floor
    .box(height, width, length, centered=(False, True, False))
)

# Combine the two rectangles
assembly = floor.union(wall)

# Export to STL
assembly.val().exportStl("ToT.stl")