import cadquery as cq

# Parameters
overall_size = 1.5
corner_radius_outer = 0.157235
height = 0.655147
inner_size = 1.44759
corner_radius_inner = 0.13103

# 1. Create the outer square with rounded corners and extrude
outer = (
    cq.Workplane("XY")
    .rect(overall_size, overall_size)
    .fillet(corner_radius_outer)
    .extrude(height)
)

# 2. Create the inner square with rounded corners and extrude as a separate solid
inner = (
    cq.Workplane("XY")
    .rect(inner_size, inner_size)
    .fillet(corner_radius_inner)
    .extrude(height)
    .translate((0, 0, 0))
)

# 3. Cut the inner square from the outer solid
result = outer.cut(inner)

# 4. Center the mold vertically (move by -height/2)
result = result.translate((0, 0, -height / 2))

# 5. Export to STL
result.val().exportStl("ToT.stl")