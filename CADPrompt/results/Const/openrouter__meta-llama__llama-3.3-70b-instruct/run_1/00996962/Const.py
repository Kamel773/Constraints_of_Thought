from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
plate = cq.Workplane("XY").rect(1.5, 1.37143).extrude(0.078171)

# Step 2: Sketch a smaller rectangle for the slotted groove on the front profile.
groove = cq.Workplane("XY").rect(0.085714, 0.078171).extrude(0.078171).translate((0.685714, 0, 0))

# Step 3: Position the smaller rectangle at the specified location on the larger rectangle.
# No additional code is needed here, as the translation in Step 2 already positions the groove.

# Step 4: Subtractively extrude the smaller rectangle to create the slotted groove.
result = plate.cut(groove)

# Export the result as an STL file.
result.val().exportStl("Const.stl")