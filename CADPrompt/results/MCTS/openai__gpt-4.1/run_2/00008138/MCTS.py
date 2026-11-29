import cadquery as cq

# Parameters
d_outer = 0.07812  # Outer diameter
r_outer = d_outer / 2

d_inner = 0.046741  # Inner diameter
r_inner = d_inner / 2

height = 0.75
z_translate = height / 2

# 1. Sketch two concentric circles on the XY plane
result = (
    cq.Workplane("XY")
    .circle(r_outer)
    .circle(r_inner)
    # 2. Extrude the region between the two circles
    .extrude(height)
    # 3. Translate along Z to center vertically
    .translate((0, 0, z_translate))
)

# Export as STL
result.val().exportStl("MCTS.stl")