import cadquery as cq

# Parameters
height = 0.75
outer_dia = 0.078575
inner_dia = 0.058318
cut_dia = 0.078654

# 1. Create the hollow cylinder
hollow_cyl = (
    cq.Workplane("XY")
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(height)
)

# 2. Create the semi-circular cutting tool, centered at cylinder mid-height
cut_height = height / 2
cut_tool = (
    cq.Workplane("XZ")
    .center(0, cut_height)
    .moveTo(0, 0)
    .radiusArc((cut_dia/2, 0), cut_dia/2)
    .lineTo(-cut_dia/2, 0)
    .close()
    .extrude(outer_dia)
    .translate((0, 0, -outer_dia/2))
)

# 3. Cut the semi-circular shape from the cylinder
result = hollow_cyl.cut(cut_tool)

# 4. Export to STL
result.val().exportStl("CoT.stl")
