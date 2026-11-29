from cadquery import cq

# Step 1: Create a rectangle with dimensions 0.525 units in length, 0.75 units in width, and 0.1125 units in height as the base of the object.
rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)

# Step 2: Sketch an isosceles trapezium with a longer base of 0.525 units, a shorter base of 0.3 units, and a height of 0.1125 units, then position it on the rectangle so that its smaller base is attached to one of the longer edges of the rectangle.
trapezium = (
    cq.Workplane("XY")
    .moveTo(-0.2625 + 0.15, 0)
    .line(0.3, 0)
    .line(0, 0.1125)
    .line(0.225, 0)
    .close()
    .extrude(0.75)
)

# Step 3: Extrude the combined sketch of the rectangle and trapezium by 0.75 units to form the 3D object, ensuring proper alignment and centering in the 3D space.
result = rect.union(trapezium)
result.val().exportStl("MCTS.stl")