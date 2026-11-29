import cadquery as cq

# Helper function to create a right trapezoid profile (2D)
def right_trapezoid(base, top, height):
    # The right side is vertical (right trapezoid)
    # Place base at y=0, top at y=height
    # The base is wider than the top; left sides are aligned
    # Points: (0,0), (base,0), (top, height), (0, height)
    return [
        (0, 0),
        (base, 0),
        (top, height),
        (0, height)
    ]

# Parameters for first trapezoid
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# Parameters for second trapezoid
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# Create first trapezoidal prism
trapezoid1_profile = right_trapezoid(base1, top1, height1)
# Center the profile along X axis for easier alignment
x_offset1 = (base1 - top1) / 2
profile1_pts = [(x - x_offset1, y) for (x, y) in trapezoid1_profile]

trapezoid1 = (
    cq.Workplane("XY")
    .polyline(profile1_pts)
    .close()
    .extrude(width1)
)

# Create second trapezoidal prism
trapezoid2_profile = right_trapezoid(base2, top2, height2)
x_offset2 = (base2 - top2) / 2
profile2_pts = [(x - x_offset2, y) for (x, y) in trapezoid2_profile]

trapezoid2 = (
    cq.Workplane("XY")
    .polyline(profile2_pts)
    .close()
    .extrude(width2)
)

# Position second trapezoid so it attaches to the right face of the first
# The right face of trapezoid1 is at X = base1/2 (since centered), extruded in +Z
# We'll attach the second prism along the same Y/Z orientation, placing its left face flush with the right face of the first prism

# Compute the translation along X to align left face of trapezoid2 with right face of trapezoid1
# The rightmost X of trapezoid1's base/top is:
trapezoid1_right = base1/2
trapezoid2_left = -base2/2
x_translation = (base1/2) - (-base2/2)  # move left face of 2 to right face of 1

# For visual interest and to match the language, let's slightly rotate the second prism to emphasize attachment
rotation_angle = 0  # degrees; can be adjusted if a tilt is desired (e.g., 0-10)

# Also, align the bottom (Y=0) of both prisms
# Since both are created on XY, this is already aligned

# Place the second prism
trapezoid2_aligned = (
    trapezoid2
    .rotate((0,0,0), (0,1,0), rotation_angle)
    .translate((x_translation, 0, 0))
)

# Combine the two prisms
result = trapezoid1.union(trapezoid2_aligned)

# Export as STL
result.val().exportStl("MCTS.stl")