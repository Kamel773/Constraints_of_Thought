import cadquery as cq
import math

# Dimensions for the three parts
# Part 1: Base rectangle
base_length = 1.40217
base_width = 0.062517
base_height = 0.75

# Part 2: Second rectangle (on top of base)
rect2_length = 1.27174
rect2_width = 0.103421  # Slightly wider than base
rect2_height = 0.75

# Part 3: Isosceles trapezoid (on top of part 2)
trap_base = 1.33696  # Bottom width
trap_top = 1.2       # Slightly smaller than base
trap_height = 0.75
trap_angle = 72  # degrees

# Start with the base rectangle
result = (
    cq.Workplane("XY")
    .box(base_length, base_width, base_height)
)

# The second rectangle sits on top of the base
# Centered in X, but its width is slightly larger than the first
result = (
    result.union(
        cq.Workplane("XY")
        .transformed(offset=(0, 0, base_height/2 + rect2_height/2))
        .box(rect2_length, rect2_width, rect2_height)
    )
)

# The trapezoid sits on top of the second rectangle
# We'll center it in X, and in Y (it is a thin plate like the rectangles)
# To draw the trapezoid, we'll use a polyline
trap_y = rect2_width/2  # Centered in Y
trap_z = base_height + rect2_height  # Top surface of part 2

# Trapezoid profile points (in X-Y plane)
trap_half_base = trap_base / 2
trap_half_top = trap_top / 2
trap_thickness = 0.11  # Slightly longer than rect2_width

trapezoid = (
    cq.Workplane("XY")
    .transformed(offset=(0, 0, trap_z + trap_height/2))
    .polyline([
        (-trap_half_base, -trap_thickness/2),
        (trap_half_base, -trap_thickness/2),
        (trap_half_top, trap_thickness/2),
        (-trap_half_top, trap_thickness/2),
        (-trap_half_base, -trap_thickness/2),
    ])
    .close()
    .extrude(trap_height)
)

result = result.union(trapezoid)

# Export to STL
result.val().exportStl("CoT.stl")