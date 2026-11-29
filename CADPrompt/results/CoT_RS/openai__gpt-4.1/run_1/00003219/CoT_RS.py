import cadquery as cq

# Step 1: Define the base workplane
wp = cq.Workplane("XY")

# Step 2: Create a cylinder with the specified radius and height
cylinder = wp.circle(0.27226).extrude(1.23718)

# Step 3: Export the solid as an STL file
cylinder.val().exportStl("CoT_RS.stl")