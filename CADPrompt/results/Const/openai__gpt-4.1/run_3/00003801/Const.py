import cadquery as cq

# Step 1: Create the main cylindrical body
outer_diameter = 1.5
height = 0.09494
main_body = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the central cylindrical hole
hole_diameter = 0.93038
hole = cq.Workplane("XY").circle(hole_diameter / 2).extrude(height)

# Step 3: Subtract the hole from the main body
donut = main_body.cut(hole)

# Export the final object as STL
donut.val().exportStl("Const.stl")