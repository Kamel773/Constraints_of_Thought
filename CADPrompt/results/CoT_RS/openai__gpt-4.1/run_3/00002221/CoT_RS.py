import cadquery as cq

# Dimensions
length = 0.75     # long edge of rectangle
width  = 0.0625   # short edge of rectangle
height = 0.0034   # thickness

# First rectangle (acts as 'floor')
floor = cq.Workplane("XY").rect(length, width).extrude(height)

# Second rectangle (acts as 'wall'), perpendicular to first
# Place its long edge flush with the long edge of the first rectangle, standing up
# We rotate it 90 degrees and align one edge
wall = (
    cq.Workplane("XY")
    .workplane(offset=height)  # move above the floor
    .transformed(rotate=(90, 0, 0))  # rotate about X so it's vertical
    .rect(length, width)
    .extrude(height)
    .translate((0, width/2 + height/2, height/2))
)

# Combine the two solids
total = floor.union(wall)

# Export to STL
total.val().exportStl("CoT_RS.stl")
