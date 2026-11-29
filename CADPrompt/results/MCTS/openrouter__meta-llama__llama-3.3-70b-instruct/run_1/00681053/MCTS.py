from cadquery import cq

# Step 1: Sketch two rectangles with dimensions 0.46077 units in length, 0.75 units in width, and 0.048077 units in height, positioned to form an obtuse angle.
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Extrude the sketch of the two connected rectangles to a height of 0.048077 units, ensuring a single shared edge to represent the book spine.
assembly = rect1.union(rect2)

# Step 3: Position and orient the extruded rectangles to achieve the open book shape by applying transformations, ensuring the single shared edge remains intact to simulate the book spine.
result = (cq.Workplane("XY")
           .add(assembly)
           .translate((0, 0, 0))
           .rotate((0, 0, 0), (0, 0, 1), 45)
           .add(rect2.val().translate((0.230385, 0, 0)).rotate((0, 0, 0), (0, 0, 1), -45))
           )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")