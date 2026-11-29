from cadquery import cq

# Create the larger base cylinder
base_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.114796)

# Create the smaller top cylinder
smaller_cylinder = cq.Workplane("XY").circle(0.589285).extrude(0.306123)

# Position the smaller cylinder on top of the larger one
result = base_cylinder.union(smaller_cylinder.translate((0, 0,0.114796)))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")