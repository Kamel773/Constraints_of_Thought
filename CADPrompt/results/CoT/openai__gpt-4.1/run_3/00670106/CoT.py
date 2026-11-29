import cadquery as cq

# Step 1: Create a workplane on the YZ plane (which has its normal along the X-axis)
wp = cq.Workplane('YZ')

# Step 2: Draw a circle with diameter 1.5 units
# Step 3: Extrude the circle along the X-axis by 0.440903 units
cylinder = wp.circle(1.5 / 2).extrude(0.440903)

# Step 4: Export to STL
cylinder.val().exportStl("CoT.stl")