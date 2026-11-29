import cadquery as cq

# Parameters
height = 0.75
outer_diam = 0.078575
inner_diam = 0.058318
cut_diam = 0.078654

# 1. Create the hollow cylinder
hollow_cyl = (
    cq.Workplane("XY")
    .circle(outer_diam/2)
    .circle(inner_diam/2)
    .extrude(height)
)

# 2. Create the semi-circular cut profile
# The semi-circle will be extruded through the cylinder
# Place the semi-circle in the middle of the cylinder height
# The semi-circle will be constructed in the XZ plane and then extruded in Y
mid_height = height / 2

semi_circle = (
    cq.Workplane("XZ", origin=(0, 0, mid_height))
    .center(0, 0)
    .radiusArc((cut_diam/2, 0), cut_diam/2)
    .lineTo(-cut_diam/2, 0) # close the arc
    .close()
    .extrude(outer_diam, both=True) # extrude through the cylinder in Y
)

# 3. Subtract the semi-circular cut from the cylinder
result = hollow_cyl.cut(semi_circle)

# 4. (Optional) Rotate or position the cut as needed (already centered)

# 5. Export as STL
result.val().exportStl("CoT_RS.stl")
