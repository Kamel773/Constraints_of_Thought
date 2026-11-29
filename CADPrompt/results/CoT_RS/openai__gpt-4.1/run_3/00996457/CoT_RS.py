import cadquery as cq

# Parameters
offset = 0.260308
r_large = 0.489821
r_small = 0.319623
extrude_height = 0.006808

# Create main profile: two overlapping large circles
main_profile = (
    cq.Workplane("XY")
    .center(-offset/2, 0).circle(r_large)
    .center(offset, 0).circle(r_large)
)

# Make a 2D union using .consolidate() or .union()
# Note: In modern cadquery, 2D union happens automatically as a single Wire.
# If union is needed, use .consolidate() for 2D profiles, not .union() which is for solids.

# Extrude the main profile
solid = main_profile.extrude(extrude_height)

# Create holes as separate workplane and cut them out
holes = (
    cq.Workplane("XY")
    .center(-offset, 0).circle(r_small)
    .center(offset, 0).circle(r_small)
    .extrude(extrude_height * 2)
)

result = solid.cut(holes)

# Export as STL
result.val().exportStl("CoT_RS.stl")
