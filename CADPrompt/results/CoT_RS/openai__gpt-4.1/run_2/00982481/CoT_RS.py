import cadquery as cq

# Step 1: Create the base cylinder
base_height = 0.681818
base_diameter = 0.681818
base = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the larger circle near the top of the cylinder
circle_diameter = 1.5
second_height = 0.252273
# Move to the top face of the base cylinder
larger_cylinder = (
    base
    .faces("+Z")
    .workplane()
    .circle(circle_diameter / 2)
    .extrude(second_height)
)

# Export as STL
larger_cylinder.val().exportStl("CoT_RS.stl")