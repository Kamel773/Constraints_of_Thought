import cadquery as cq

# Dimensions
length = 0.75       # long edge of rectangle
width = 0.0625      # short edge of rectangle
height = 0.0034     # extrusion height

# First rectangle (floor)
floor = cq.Workplane("XY").box(length, width, height)

# Second rectangle (wall), perpendicular to the floor
# Position the wall so it shares the long edge (length) with the floor, and is perpendicular
# Rotate wall 90 deg about X so it stands up, then shift so the bottom edge touches the top face of the floor
wall = (
    cq.Workplane("XY")
    .box(length, width, height)
    .rotate((0, 0, 0), (1, 0, 0), 90)
    .translate((0, (width / 2) + (height / 2), (height / 2) + (width / 2)))
)

# Combine floor and wall
result = floor.union(wall)

# Export result
result.val().exportStl("CoT_RS.stl")