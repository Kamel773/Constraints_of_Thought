import cadquery as cq

# Parameters
cylinder_diameter = 1.5
cylinder_height = 0.440903

# Step 1: Create the main cylinder body (default axis is Z)
result = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Orient the cylinder so its axis aligns with the X-axis
# Rotate -90 degrees about Y so Z-axis becomes X-axis
result = result.rotate((0,0,0), (0,1,0), -90)

# Export the solid
result.val().exportStl("Const.stl")