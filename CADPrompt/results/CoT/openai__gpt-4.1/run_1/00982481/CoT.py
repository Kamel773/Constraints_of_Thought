import cadquery as cq

# Step 1: Create the first cylinder
cylinder_height = 0.681818
cylinder_diameter = 0.681818
cylinder = cq.Workplane("XY").circle(cylinder_diameter / 2).extrude(cylinder_height)

# Step 2: Create the larger circle near the top and extrude it
large_circle_diameter = 1.5
large_cylinder_height = 0.252273
# Place the new circle at the top face of the first cylinder
enlarged_section = (
    cylinder
    .faces("+Z")
    .workplane()
    .circle(large_circle_diameter / 2)
    .extrude(large_cylinder_height)
)

# Export to STL
enlarged_section.val().exportStl("CoT.stl")