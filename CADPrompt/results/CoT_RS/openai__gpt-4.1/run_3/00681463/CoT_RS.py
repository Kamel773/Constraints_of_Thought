import cadquery as cq

# Define dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Precompute X coordinates for edges
x1 = length / 2
x2 = -length / 2

# Create the base box and fillet the four vertical edges at x = +/- x1
result = (
    cq.Workplane("XY")
    .box(length, width, height)
    # Select the four vertical edges along the length (parallel to Z axis, at x = +/- length/2)
    .edges(f"|Z and (abs(X) == {x1:.6f})")
    .fillet(fillet_radius)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")
