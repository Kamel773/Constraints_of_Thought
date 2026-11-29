import cadquery as cq

# Parameters
d_outer = 0.078575  # Outer diameter of cylinder
d_inner = 0.058318  # Inner diameter of cylinder
height = 0.75        # Height of cylinder
semi_diameter = 0.078654  # Diameter of the semi-circular cut

# 1. Create the hollow cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# 2. Sketch the semi-circular profile on the midplane (XZ plane at half height)
# The semi-circle will be used to cut through the cylinder
mid_z = height / 2

# The semi-circular cut will be made by extruding a 2D half-circle (a semicircle profile) through the cylinder
# We'll extrude it wide enough to fully cut the cylinder
cut_width = d_outer * 1.5  # Ensure it's wide enough

# The semi-circular profile is on the XZ plane, centered on the cylinder axis and at the middle height
delta = semi_diameter / 2

semi_cut = (
    cq.Workplane("XZ")
    .workplane(offset=mid_z)
    .center(0, 0)
    .moveTo(-delta, 0)
    .threePointArc((0, delta), (delta, 0))
    .lineTo(delta, -cut_width)
    .lineTo(-delta, -cut_width)
    .close()
    .extrude(d_outer * 2, both=True)
)

# 3. Cut the semi-circular profile through the cylinder
final_obj = cylinder.cut(semi_cut)

# Export the result as STL
final_obj.val().exportStl("MCTS.stl")