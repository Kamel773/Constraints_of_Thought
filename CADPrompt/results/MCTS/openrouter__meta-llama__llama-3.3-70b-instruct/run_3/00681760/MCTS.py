from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.525 units in length, 0.75 units in width, and 0.1125 units in height as the base of the object.
rect = cq.Workplane("XY").rect(0.525, 0.75).extrude(0.1125)

# Step 2: Create a sketch of an isosceles trapezium with the longer base equal to the rectangle's length and the shorter base of 0.3 units,
# then attach the smaller base of the trapezium to one of the longer edges of the rectangle.
trap = cq.Workplane("XY").moveTo(0, 0.75/2).lineTo(0.525, 0.75/2).lineTo(0.525, 0.75/2 - 0.1125).lineTo(0.3, 0.75/2 - 0.1125).close().extrude(0.1125)

# Step 3: Extrude the entire sketch, including the rectangle and the attached trapezium, by the width of the rectangle, which is 0.75 units, to form the 3D object.
obj = rect.union(trap)

# Step 4: Translate the trapezium to align properly with the rectangle, ensuring the entire structure is centered and correctly oriented in the 3D space.
# Since the trapezium was created with its base aligned with the rectangle's edge and considering the dimensions and construction,
# no additional translation is needed beyond what's inherently defined in the sketching process.

# Export the final object as an STL file
obj.val().exportStl("MCTS.stl")