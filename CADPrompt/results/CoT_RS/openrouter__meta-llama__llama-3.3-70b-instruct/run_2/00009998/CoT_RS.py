from cadquery import cq

# Create the rectangle
rect = cq.Workplane("XY").rect(0.333333, 0.66667).extrude(0.083333)

# Create the cylinder
 cyl = cq.Workplane("XY").circle(0.22222).extrude(0.666667)

# Create a new CadQuery assembly
result = rect.union(cyl.translate([0.333333/ 2 - 0.22222/2 - 0.033333, 0,0.083333]))

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")