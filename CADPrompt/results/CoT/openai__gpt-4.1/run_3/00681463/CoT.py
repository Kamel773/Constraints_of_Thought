import cadquery as cq

# Parameters
dx = 1.5         # length
w = 0.004152     # width
h = 0.720946     # height
fillet_r = 0.001  # Fillet radius must be smaller than half the smallest width/wall

# Create the rectangular box
result = (
    cq.Workplane("XY")
    .box(dx, w, h)
    # Select the four vertical edges along the length (parallel to X axis)
    .edges("|X")
    .fillet(fillet_r)
)

# Export as STL
result.val().exportStl("CoT.stl")
