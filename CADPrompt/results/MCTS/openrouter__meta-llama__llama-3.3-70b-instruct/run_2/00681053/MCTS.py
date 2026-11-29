from cadquery import cq

# Step 1: Sketch two rectangles with dimensions 0.46077 units in length, 0.75 units in width, and 0.048077 units in height, positioned to form an obtuse angle.
rect1 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)
rect2 = cq.Workplane("XY").rect(0.46077, 0.75).extrude(0.048077)

# Step 2: Extrude the sketch of the two rectangles to a height of 0.048077 units, ensuring that only one edge connects them to form the book spine.
comp = cq.Compound.makeCompound([rect1.val(), rect2.val().translate((0, 0, 0)).rotate(cq.Vector(0, 1, 0), 120)])

# Step 3: Position and orient the extruded rectangles to achieve the desired open book shape, using transformations to refine the angle and alignment of the book's covers.
result = comp.val().exportStl("MCTS.stl")