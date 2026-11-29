import cadquery as cq

# Parameters
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75
z_offset = height / 2  # 0.375

# 1. Create two concentric circles on the XY plane
result = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)

    # 2. Extrude the area between the two circles
    .extrude(height)

    # 3. Translate the hollow cylinder along Z-axis to center it vertically
    .translate((0, 0, z_offset))
)

# Export as STL
result.val().exportStl("MCTS.stl")