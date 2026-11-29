from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
rect = cq.Workplane("XY").rect(0.47368, 0.31579).extrude(0.75)

# Step 2: Position a cylinder above the midpoint of the rectangle.
cyl = cq.Workplane("XY").circle(0.098103).extrude(0.75 + 0.146132)

# Step 3: Negatively extrude the cylinder through the block to create a circular hole.
hole = rect.cut(cyl)

# Step 4: Create a thin slit extending from the top of the circular hole to the shorter edge of the rectangle.
slit = cq.Workplane("XY").rect(0.007895, 0.196132).extrude(0.75)
slit = slit.translate((0.47368 / 2 - 0.007895 / 2, 0.31579 / 2 - 0.196132 / 2, 0.75 - 0.146132))
slit = hole.cut(slit)

# Step 5: Combine the rectangular block, circular hole, and thin slit into a single object.
obj = slit

# Export the object as an STL file
obj.val().exportStl("Const.stl")