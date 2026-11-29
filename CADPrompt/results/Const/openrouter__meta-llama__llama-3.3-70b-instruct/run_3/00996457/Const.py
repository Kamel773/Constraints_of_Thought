from cadquery import cq

# Step 1: Create two overlapping circles with a radius of 0.489821 units.
_circle1 = cq.Workplane("XY").circle(0.489821).translate((0,0))
_circle2 = cq.Workplane("XY").circle(0.489821).translate((0.260308, 0))

# Step 2: Position the circles such that their centers are offset by 0.260308 units along the x-axis.
# This is already handled in Step 1.

# Step 3: Create two smaller overlapping circles with a radius of 0.319623 units, centered at the same points as the larger circles.
_smallCircle1 = cq.Workplane("XY").circle(0.319623).translate((0, 0))
_smallCircle2 = cq.Workplane("XY").circle(0.319623).translate((0.260308, 0))

# Step 4: Combine the larger circles using a Boolean union operation to create the original shape.
_originalShape = _circle1.union(_circle2)

# Step 5: Use the smaller circles to create holes in the original shape by applying a Boolean subtraction operation.
_resultingShape = _originalShape.cut(_smallCircle1.union(_smallCircle2))

# Step 6: Extrude the resulting 2D shape to a height of 0.00688 units to form the 3D object.
_extrudedShape = _resultingShape.extrude(0.00688)

# Export the 3D object as an STL file.
_extrudedShape.val().exportStl("Const.stl")