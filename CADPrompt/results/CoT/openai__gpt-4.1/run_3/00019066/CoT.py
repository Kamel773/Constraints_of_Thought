import cadquery as cq

# Rectangle base dimensions
length = 0.345  # along X
width = 0.0024  # along Y
thickness = 0.002  # Marginal extrusion (not specified, so making it thin)

# Rod dimensions
rod_width = 0.00375  # along X
rod_length = 0.0075  # along Y
rod_height = 0.75  # along Z, 3 times length of rectangle

# Create the thin rectangle base
base = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(thickness)
)

# Place the rod at one corner (let's use the corner at (length/2, width/2))
rod = (
    cq.Workplane('XY')
    .transformed(offset=(length/2 - rod_width/2, width/2 - rod_length/2, thickness))
    .box(rod_width, rod_length, rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export as STL
result.val().exportStl("CoT.stl")
