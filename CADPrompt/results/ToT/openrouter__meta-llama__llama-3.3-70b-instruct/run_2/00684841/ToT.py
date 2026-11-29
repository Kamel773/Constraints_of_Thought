from cadquery import cq

# Create a new assembly
result = cq.Workplane("XY")

# Create a sketch of a minor sector of a circle on the XZ plane
s1 = (cq.Workplane("XZ").moveTo(0.18, 0).threePointArc((0, 0), (-0.18, 0), (0, -0.18)).close().extrude(0.750037, centered=True))

# Create a sketch of another sector with a marginally smaller radius
s2 = (cq.Workplane("XZ").moveTo(0.1799, 0).threePointArc((0, 0), (-0.1799, 0), (0, -0.1799)).close().extrude(0.750037, centered=True))

# Cut out the inside of the original object
result = s1.cut(s2)

# Translate and rotate the final object
result = result.translate((0.180047, -0.375015, 0)).rotate((0, 0, 1), 180)

# Save the output as an STL file
result.val().exportStl("ToT.stl")