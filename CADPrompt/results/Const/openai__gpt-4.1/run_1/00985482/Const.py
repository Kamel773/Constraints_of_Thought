import cadquery as cq

# Parameters
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166

# Base trapezoid vertices (in XY plane)
x0, y0 = 0, 0
x1, y0 = length, 0
x2, y1 = length - right_margin, width
x3, y1 = left_margin, width

base_trapezoid_pts = [
    (x0, y0),
    (x1, y0),
    (x2, y1),
    (x3, y1)
]

# Create the base trapezoidal face
base = (
    cq.Workplane("XY")
    .polyline(base_trapezoid_pts)
    .close()
    .extrude(height)
)

# Create the inner offset profile for the hole
# The offset must be negative to shrink inward
hole_face = (
    cq.Workplane("XY")
    .polyline(base_trapezoid_pts)
    .close()
    .offset2D(-offset)
)

# Cut the hole through the base
result = base.cut(
    hole_face.extrude(height + 1) # Extrude more than the base height to ensure through-all
)

# Export as STL
result.val().exportStl("Const.stl")