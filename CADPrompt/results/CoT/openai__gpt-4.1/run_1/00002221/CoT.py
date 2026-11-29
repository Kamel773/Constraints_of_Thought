import cadquery as cq

# Rectangle dimensions
length = 0.75       # long edge
width = 0.0625      # short edge
height = 0.0034     # thickness

# First rectangle (floor)
floor = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Second rectangle (wall), perpendicular to the first
# We'll place its long edge along the Y=width/2 edge of the floor
# To ensure the wall sits flush, shift the origin to the joining edge and rotate
wall = (
    cq.Workplane("XY")
    .workplane(offset=0)
    .center(0, width / 2)
    .rect(length, width)
    .extrude(height)
    .rotate((0, 0, 0), (1, 0, 0), 90)
)

# Move the wall so its bottom edge is flush with the edge of the floor
wall = wall.translate((0, width / 2, height / 2))

# Combine both solids
result = floor.union(wall)

# Export
result.val().exportStl("CoT.stl")