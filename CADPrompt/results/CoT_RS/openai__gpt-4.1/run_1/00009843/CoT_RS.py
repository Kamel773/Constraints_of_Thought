import cadquery as cq
import math

# Parameters for first rectangle
length1 = 1.40217
width1 = 0.062517
height1 = 0.75

# Parameters for second rectangle (slightly smaller width)
length2 = 1.27174
width2 = 0.103421
height2 = 0.75

# Parameters for trapezoid
trapezoid_base = 1.33696  # bottom base width
trapezoid_top = trapezoid_base - 0.05  # slightly smaller than base
trapezoid_height = 0.75
trapezoid_thickness = width2 + 0.02  # slightly longer than the rectangle2 width
trapezoid_angle = 72 # degrees

# Start with first rectangle
part1 = (
    cq.Workplane("XY")
    .rect(length1, width1)
    .extrude(height1)
)

# Second rectangle on top of first
part2 = (
    cq.Workplane("XY")
    .workplane(offset=height1)
    .rect(length2, width2)
    .extrude(height2)
)

# Trapezoid on top of second rectangle
# Calculate the y-coordinates for the vertices
# The center will be at (0,0), so we build the trapezoid accordingly
# Since CadQuery has no built-in trapezoid, we use a polyline
trapezoid_wplane = (
    cq.Workplane("XY")
    .workplane(offset=height1 + height2)
)

# Vertices for the trapezoid profile (centered on x-axis, extruding along y)
base_half = trapezoid_base / 2

top_half = trapezoid_top / 2

trapezoid_points = [
    (-base_half, -trapezoid_thickness/2),  # bottom left
    (base_half, -trapezoid_thickness/2),   # bottom right
    (top_half, trapezoid_thickness/2),     # top right
    (-top_half, trapezoid_thickness/2),    # top left
    (-base_half, -trapezoid_thickness/2)   # close the shape
]

part3 = (
    trapezoid_wplane
    .polyline(trapezoid_points)
    .close()
    .extrude(trapezoid_height)
)

# Combine all parts
result = part1.union(part2).union(part3)

# Export to STL
result.val().exportStl("CoT_RS.stl")
