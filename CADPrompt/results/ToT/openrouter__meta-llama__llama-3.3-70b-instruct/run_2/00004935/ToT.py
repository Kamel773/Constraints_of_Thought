from cadquery import cq

# Create the base cylinder
base_cylinder = (
    cq.Workplane('XY')
    .circle(0.75)
    .extrude(0.114796)
)

# Create the top cylinder
top_cylinder = (
    cq.Workplane('XY')
    .circle(0.589285)
    .extrude(0.306123)
)

# Position the top cylinder on top of the base cylinder
result = (
    base_cylinder
    .union(top_cylinder.translate((0, 0, 0.114796)))
)

# Save the result to an STL file
result.val().exportStl('ToT.stl')