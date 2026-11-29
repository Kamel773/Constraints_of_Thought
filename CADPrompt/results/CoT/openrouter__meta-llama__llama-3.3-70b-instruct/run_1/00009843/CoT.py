from cadquery import cq

# Create the first rectangle
result = (cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75))

# Create the second rectangle on top of the first one
result = result.union(cq.Workplane("XY", (0, 0, 0.75)).rect(1.27174, 0.103421).extrude(0.75))

# Create the isosceles trapezoid on top of the second rectangle
trapezoid = (cq.Workplane("XY", (0, 0, 1.5)).circle(1.33696/2).polygon(4, True).extrude(0.75).rotate((0,0,0), (0,0,1), 72).translate((0, -0.062517/2 + 0.103421/2, 0)))
result = result.union(trapezoid)

# Save the result as an STL file
result.val().exportStl("CoT.stl")