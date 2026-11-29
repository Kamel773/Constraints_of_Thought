import cadquery as cq

# Step 1: Create hollow cylinder
outer_diam = 0.078575
inner_diam = 0.058318
height = 0.75
cyl = (
    cq.Workplane('XY')
    .circle(outer_diam / 2)
    .circle(inner_diam / 2)
    .extrude(height)
)

# Step 2: Create semi-circular profile at mid-height
semi_diam = 0.078654
semi_radius = semi_diam / 2
mid_height = height / 2
# Create semi-circle on a plane perpendicular to cylinder axis, position at mid-height
semi_profile = (
    cq.Workplane('XZ').workplane(offset=mid_height)
    .center(0, 0)
    .moveTo(-semi_radius, 0)
    .threePointArc((0, semi_radius), (semi_radius, 0))
    .lineTo(-semi_radius, 0)
    .close()
)

# Step 3: Extrude the semi-circular profile through the cylinder to cut
# Extrude wide enough to fully cut through the cylinder (thickness > outer_diam)
cut_depth = outer_diam * 2
cut = semi_profile.extrude(cut_depth, both=True)

# Cut the semi-circular extrusion from the cylinder
result = cyl.cut(cut)

result.val().exportStl("MCTS_with_CoT.stl")