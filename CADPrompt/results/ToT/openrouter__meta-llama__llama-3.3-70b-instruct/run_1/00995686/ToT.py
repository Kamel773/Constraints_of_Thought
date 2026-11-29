from cadquery import cq

cq = cq
# Create a hollow cylinder with an outer diameter of 0.702675 units and a wall thickness of 0.049281 units
result = (cq.Workplane("XY").circle(0.3513375).extrude(0.75).faces("<Z").fillet(0.049281)).union(
    cq.Workplane("XY").circle(0.30245625).extrude(0.75))
# Cut out a sector of this hollow cylinder by removing a box-shaped section that intersects with the cylinder
result = result.cut(cq.Workplane("XY").rect(0.702675, 0.75).extrude(0.702675))
# Save the output as an STL file
result.val().exportStl("ToT.stl")