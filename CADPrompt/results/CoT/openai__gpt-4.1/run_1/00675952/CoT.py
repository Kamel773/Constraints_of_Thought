import cadquery as cq

# Dimensions
base_length = 1.49593
top_length = 0.910569
height = 0.382114
prism_width = 0.589754
x_shift = 0.026423

# Calculate the half-lengths
base_half = base_length / 2
top_half = top_length / 2
h2 = height / 2

# Trapezoid vertices (centered at origin, then shifted on x by x_shift)
# Bottom base is at y = -h2, top base at y = +h2
points = [
    (-base_half + x_shift, -h2),
    ( base_half + x_shift, -h2),
    ( top_half  + x_shift,  h2),
    (-top_half  + x_shift,  h2)
]

# Create the 2D trapezoid
trapezoid = cq.Workplane("XY").polyline(points).close()

# Extrude to make the prism
prism = trapezoid.extrude(prism_width)

# Export to STL
prism.val().exportStl("CoT.stl")
