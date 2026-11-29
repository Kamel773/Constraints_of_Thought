import cadquery as cq

# Step 1: Define parameters for the first right trapezoid
base1 = 1.11043
top1 = 0.55953
height1 = 0.625913
width1 = 1.0011

# The right angle is at the bottom left corner
# We'll define the base at y=0, and the right vertical edge at x=base1
# The top is offset horizontally by (base1 - top1) at the top
trapezoid1_points = [
    (0, 0),                                 # bottom left
    (base1, 0),                             # bottom right
    (top1, height1),                        # top right
    (0, height1)                            # top left
]

# Step 2: Extrude the first trapezoid profile
trapezoid1_profile = cq.Workplane("XY").polyline(trapezoid1_points).close()
trapezoid1_solid = trapezoid1_profile.extrude(width1)

# Step 3: Define parameters for the second right trapezoid
base2 = 1.27908
top2 = 0.619642
height2 = 0.75
width2 = 0.201835

# The right angle is at the bottom left corner
trapezoid2_points = [
    (0, 0),                                 # bottom left
    (base2, 0),                             # bottom right
    (top2, height2),                        # top right
    (0, height2)                            # top left
]

# Step 4: Extrude the second trapezoid profile
trapezoid2_profile = cq.Workplane("XY").polyline(trapezoid2_points).close()
trapezoid2_solid = trapezoid2_profile.extrude(width2)

# Step 5 & 6: Position and attach the second prism to the first
# The right face of the first prism is at x = base1, spanning y=0 to height1, z=0 to width1
# The bottom left of the second prism should align with the bottom right edge of the first

trapezoid2_solid_pos = trapezoid2_solid.translate((base1, 0, 0))

# Combine the solids
result = trapezoid1_solid.union(trapezoid2_solid_pos)

# Export the result
result.val().exportStl("Const.stl")