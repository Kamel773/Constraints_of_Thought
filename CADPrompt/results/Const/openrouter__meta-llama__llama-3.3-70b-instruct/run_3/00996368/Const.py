from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.399631, 0.091591)

# Step 2: Attach a semi-hexagonal section to the longer edge of the rectangle.
semi_hex = rect.workplane().moveTo(0, 0).lineTo(0.188808/2, 0).lineTo(0.188808/2 + 0.094404/2, 0.081827).lineTo(0.188808/2, 0.081827*2).lineTo(0, 0.081827).close()

# Step 3: Extrude the combined sketch to form the 3D object with specified depth.
ext = rect.union(semi_hex).extrude(0.133054)

# Save the output with .val().exportStl("Const.stl")
result = ext.val()
result.exportStl("Const.stl")