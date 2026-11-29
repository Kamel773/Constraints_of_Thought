from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.86802, 0.86802).extrude(0.152284)

# Draw a semi-circle with a diameter of 0.86802 units and attach it to the top of the square
semicircle = (cq.Workplane("XY").moveTo(0, 0.86802).circle(0.86802/2)).extrude(0.152284)

# Union the square and semicircle
result = result.union(semicircle)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")