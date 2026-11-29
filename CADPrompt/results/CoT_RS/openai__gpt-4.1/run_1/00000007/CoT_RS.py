import cadquery as cq

# Step 1: Create a workplane
wp = cq.Workplane('XY')

# Step 2: Draw a circle with radius 0.75 units
circle = wp.circle(0.75)

# Step 3: Extrude the circle by 0.20923 units
solid = circle.extrude(0.20923)

# Step 4: Export the solid to an STL file
solid.val().exportStl('CoT_RS.stl')