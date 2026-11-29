import cadquery as cq

# Step 1: Create a 2D rectangle on the XY plane
rect = cq.Workplane('XY').rect(0.42, 0.75)

# Step 2: Extrude the rectangle by 0.015 units
solid = rect.extrude(0.015)

# Step 3: Export the solid as STL
solid.val().exportStl('CoT_RS.stl')