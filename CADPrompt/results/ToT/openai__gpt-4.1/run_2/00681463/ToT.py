import cadquery as cq

# Define dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Create the base box
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Select the long (lengthwise) vertical edges for filleting
    .edges('|Z and (>X or <X)')
    .fillet(fillet_radius)
)

# Export to STL
result.val().exportStl("ToT.stl")