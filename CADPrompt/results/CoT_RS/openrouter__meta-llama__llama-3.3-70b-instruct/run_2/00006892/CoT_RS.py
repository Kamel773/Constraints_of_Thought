from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 0.52105).extrude(0.15789)

# Calculate the diameter of the semi-circle
semi_circle_diameter = 0.5 * 1.5 + 2 * 0.067116

# Cut out a semi-circle shape from the length of the rectangular prism
result = result.faces("<Z").workplane().moveTo(0.75 - semi_circle_diameter/2, 0).circle(semi_circle_diameter/2).extrude(0.15789, combine=False)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")