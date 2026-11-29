from cadquery import Assembly, cq

cq = cq

# Create a rectangular prism
rect_prism = (cq.Workplane("XY").rect(1.5, 0.52105).extrude(0.15789))

# Calculate the diameter of the semi-circle
semi_circle_diameter = 0.75 + 2 * 0.067116

# Create a semi-circle and extrude it through the height of the prism
semi_circle = (cq.Workplane("XY").move(0.75, 0).circle(semi_circle_diameter / 2).extrude(0.15789))

# Cut out the semi-circle from the rectangular prism
result = rect_prism.cut(semi_circle)

# Save the result as an STL file
result.val().exportStl("ToT.stl")