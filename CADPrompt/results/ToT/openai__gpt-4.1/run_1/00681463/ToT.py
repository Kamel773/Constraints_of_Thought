import cadquery as cq

# Parameters
total_length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Create the rectangular box
result = (
    cq.Workplane("XY")
    .box(total_length, width, height)
    # Select long edges (along length)
    .edges('|Y')
    .fillet(fillet_radius)
)

# Export as STL
result.val().exportStl("ToT.stl")