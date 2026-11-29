from cadquery import cq

# Create a new CadQuery assembly
# assembly = cq.Assembly()  # This line is not necessary for this example

# Step 1: Create the first rectangle and extrude it
rect1 = cq.Workplane("XY").rect(1.40217, 0.062517).extrude(0.75)

# Step 2: Create the second rectangle on top of the first one
rect2 = cq.Workplane("XY").rect(1.27174, 0.103421).extrude(0.75)

# Step 3: Create the isosceles trapezoid on top of the second rectangle
trap = cq.Workplane("XY").moveTo(0, 0.0517105).lineTo(1.33696/2, 0.0517105).lineTo(1.33696/2, 0).lineTo(0, 0).close().extrude(0.75)

# Combine the three parts into one assembly
result = rect1.union(rect2.translate((0, 0, 0.75))).union(trap.translate((0, -0.025355, 1.5)))

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")