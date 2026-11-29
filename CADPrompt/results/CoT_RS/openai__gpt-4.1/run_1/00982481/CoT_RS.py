import cadquery as cq

# Step 1: Create the lower cylinder
cylinder_height = 0.681818
cylinder_diameter = 0.681818
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Create the larger circle near the top and extrude
upper_circle_diameter = 1.5
upper_circle_height = 0.252273
# Place the workplane at the top of the first cylinder
upper_cylinder = cylinder.workplane(offset=cylinder_height).circle(upper_circle_diameter / 2).extrude(upper_circle_height)

# Export the resulting solid
upper_cylinder.val().exportStl("CoT_RS.stl")