from cadquery import cq

# Step 1: Create a sketch of the first rectangle with specified dimensions.
rectangle_1 = cq.Workplane("XY").rect(0.475652, 0.049547)

# Step 2: Extrude the first rectangle to a specified height.
rectangle_1_extruded = rectangle_1.extrude(0.317101)

# Step 3: Create a sketch of the second rectangle with the same length but a smaller width.
rectangle_2 = cq.Workplane("XY").rect(0.475652, 0.198188)

# Step 4: Center the second rectangle at the same position as the first rectangle.
# This step is implicit in CADQuery as it uses the same workplane for both rectangles.

# Step 5: Extrude the second rectangle to the same height as the first rectangle.
rectangle_2_extruded = rectangle_2.extrude(0.317101)

# Step 6: Combine the two extruded rectangles to form the final tiered object.
# To create a tiered object, we need to position the second rectangle on top of the first one.
tiered_object = rectangle_1_extruded.union(rectangle_2_extruded.translate(cq.Vector(0, 0, 0.317101)))

tiered_object.val().exportStl("Const.stl")