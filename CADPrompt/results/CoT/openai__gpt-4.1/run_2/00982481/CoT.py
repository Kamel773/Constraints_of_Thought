import cadquery as cq

# Step 1: Create the base cylinder
base_height = 0.681818
diameter = 0.681818
base = cq.Workplane("XY").circle(diameter/2).extrude(base_height)

# Step 2: Create a larger circle near the top, and extrude it
large_diameter = 1.5
large_height = 0.252273  # height for the second cylindrical segment
# Place the larger circle at the top face of the first cylinder
model = base.workplane(offset=base_height).circle(large_diameter/2).extrude(large_height)

# Export the result
model.val().exportStl("CoT.stl")