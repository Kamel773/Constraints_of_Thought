from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions
rect = cq.Workplane("XY").rect(1.5, 0.40625)

# Step 2: Extrude the rectangle to create a 3D object
rect = rect.extrude(0.023438)

# Step 3: Create a small cylindrical hole with specified diameter
hole = cq.Workplane("XY").circle(0.0234375).extrude(0.023438)

# Step 4: Position the first hole centered along the width near one end
hole1 = hole.translate((0.242188, 0.203125, 0))

# Step 5: Create two additional holes symmetrically placed near the opposite end
hole2 = hole.translate((1.5 - 0.242228 - 0.0234375, 0.203125, 0))
hole3 = hole.translate((1.5 - 0.242228 - 0.0234375, 0.203125 - 2 * 0.048699, 0))

# Step 6 & 7: Apply side and width padding to the holes (already considered in positioning)

# Step 8: Translate the entire part to align the base with the origin in the Z-axis
result = rect.cut(hole1).cut(hole2).cut(hole3).translate((0, 0, 0.023438/2))

# Export the result as an STL file
result.val().exportStl("Const.stl")