import cadquery as cq

# Step 1: Create a cylinder with diameter 1.5 and height 0.440903 along Z
cyl = cq.Workplane("XY").circle(1.5/2).extrude(0.440903)

# Step 2: Rotate the cylinder so its axis aligns with the X-axis
cyl = cyl.rotate((0, 0, 0), (0, 1, 0), 90)

# Step 3: Export as STL
cyl.val().exportStl("CoT_RS.stl")