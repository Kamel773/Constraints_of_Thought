from cadquery import cq

cq = cq
# Create a new CAD query
result = (cq.Workplane("XY")
           # Draw a circle with a diameter of 0.95 units
           .circle(0.475)
           # Extrude the circle vertically to form a cylinder with a height of 0.475 units
           .extrude(0.475)
           # Center a thin rectangle on the top surface of the cylinder
           .workplane(offset=0.475)
           .rect(0.38, 0.7)
           # Extrude the rectangle vertically to about half the height of the cylinder
           .extrude(-0.2375)
           )

# Save the output as an STL file
result.val().exportStl("ToT.stl")