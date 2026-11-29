from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
result = cq.Workplane("XY").rect(0.3, 0.7).extrude(0.1)

# Step 2: Extrude the base plate to the specified height.
result = result.faces("<Z").extrude(0.3)

# Step 3: Finalize the rectangular prism with the given dimensions.
final_result = result.val()

# Export the final result as an STL file
final_result.exportStl("Const.stl")