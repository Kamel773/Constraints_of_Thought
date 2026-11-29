import cadquery as cq

# Dimensions
length = 0.75      # long edge
width = 0.0625     # short edge
height = 0.0034    # extrusion height

# First rectangle: base (like the floor)
floor = cq.Workplane("XY").box(length, width, height, centered=(True, True, False))

# Second rectangle: wall (perpendicular to floor)
# To position it, rotate 90 degrees about X, and move so its bottom edge touches the floor's long edge at y = width/2
wall = (
    cq.Workplane("XY")
    .box(length, width, height, centered=(True, True, False))
    .rotate((0,0,0), (1,0,0), 90)
    .translate((0, width/2, height))
)

# Combine the two
model = floor.union(wall)

# Export as STL
model.val().exportStl("CoT.stl")
