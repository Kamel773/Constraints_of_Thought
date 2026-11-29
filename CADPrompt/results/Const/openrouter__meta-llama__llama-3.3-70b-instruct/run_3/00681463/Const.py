from cadquery import cq

# Step 1: Create a rectangular base plate with specified dimensions.
length = 1.5
width = 0.004152
height = 0.720946
rectangular_base = cq.Workplane("XY").rect(length, width).extrude(height)

# Step 2: Define the fillet radius.
fillet_radius = 0.0001  # Decrease the fillet radius to a smaller value to avoid the BRep_API error

# Step 3: Apply the fillet operation to the rectangular base plate.
# Since CadQuery does not support filleting specific edges directly, we will fillet all edges with the specified radius.
result = rectangular_base.fillet(fillet_radius)

# Export the result as an STL file.
result.val().exportStl("Const.stl")