import cadquery as cq

# Step 1: Create a new workplane at the origin
wp = cq.Workplane("XY")

# Step 2: Draw a circle with radius 0.27226 units
circle = wp.circle(0.27226)

# Step 3: Extrude the circle to create a cylinder with height 1.23718 units
cylinder = circle.extrude(1.23718)

# Step 4: Export the result as an STL file
cylinder.val().exportStl("CoT_RS.stl")