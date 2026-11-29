from cadquery import cq

cq.UnitSystem = "mm"

# Step 1: Create the first rectangular part
first_rectangle = (cq.Workplane("XY")
                    .rect(1.40217, 0.062517)
                    .extrude(0.75))

# Step 2: Create the second rectangular part on top of the first one
second_rectangle = (cq.Workplane("XY")
                     .rect(1.27174, 0.103421)
                     .extrude(0.75)
                     .translate((0, 0, 0.75)))

# Step 3: Create a vertically opposite isosceles trapezoid on top of the second rectangle
trapezoid = (cq.Workplane("XY")
             .polyline([(0, 0), (1.33696/2, 0), (1.33696/2 - 0.1, 0.75), (-1.33696/2 + 0.1, 0.75), (-1.33696/2, 0)])
             .close()
             .extrude(0.1)
             .translate((0, 0, 1.5)))

# Combine the parts
result = first_rectangle.union(second_rectangle).union(trapezoid)

# Export the result as an STL file
result.val().exportStl("Const.stl")