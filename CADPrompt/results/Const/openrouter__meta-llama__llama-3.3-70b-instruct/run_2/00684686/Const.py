from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
result = cq.Workplane("XY").rect(0.231564, 0.028954).extrude(0.926255)

# Step 2: Sketch a smaller rectangle for the hole with dimensions 1/4th the size of the first rectangle.
hole = cq.Workplane("XY").rect(0.12897, 0.007237).extrude(0.479215)

# Step 3: Position the smaller rectangle at the bottom of the original object with a small gap.
result = result.faces("<Z").fillet(0.005463).faces(">Z").fillet(0.005463)
hole = hole.translate((0, 0, 0.005463))

# Step 4: Negatively extrude the smaller rectangle to create a rectangular hole.
result = result.cut(hole)

# Step 5: Translate the entire part to achieve the desired placement.
result = result.translate((-0.050509, -0.014477, 0.286873))

# Export the result as an STL file.
result.val().exportStl("Const.stl")