import cadquery as cq

# Parameters
top_length = 0.910569
base_length = 1.49593
height = 0.382114
width = 0.589754
x_shift = 0.026423

# Calculate the x positions for the vertices so the trapezoid is centered, then shifted
# The centroid of the trapezoid (from base to top, both centered at x=0) is at
# y_c = h*(2*b + a) / (3*(b + a)), but for shifting the shape, we can just center the face,
# then apply the required x_shift.

half_base = base_length/2
half_top = top_length/2

# Define vertices (starting from bottom left, counterclockwise)
pts = [
    (-half_base, -height/2),  # bottom left
    ( half_base, -height/2),  # bottom right
    ( half_top,  height/2),   # top right
    (-half_top,  height/2)    # top left
]

# Shift all points by x_shift
pts = [ (x + x_shift, y) for (x, y) in pts ]

# Create the trapezoidal face and extrude
result = (
    cq.Workplane("XY")
      .polyline(pts)
      .close()
      .extrude(width)
)

# Export STL
result.val().exportStl("ToT.stl")