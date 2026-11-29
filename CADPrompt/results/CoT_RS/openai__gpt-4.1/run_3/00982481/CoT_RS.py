import cadquery as cq

# Step 1: Create the base cylinder
base_height = 0.681818
base_diameter = 0.681818
base_radius = base_diameter / 2

result = cq.Workplane("XY").circle(base_radius).extrude(base_height)

# Step 2: Create the larger circle near the top and extrude
upper_diameter = 1.5
upper_radius = upper_diameter / 2
upper_height = 0.252273

# Place the workplane at the top of the base cylinder
result = result.faces("<Z").workplane().circle(upper_radius).extrude(upper_height)

# Export to STL
result.val().exportStl("CoT_RS.stl")