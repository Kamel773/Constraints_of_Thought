import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 0.567213
base_height = 0.5625

tiered = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 2: On the top face, create the smaller cylinder
small_diameter = 0.266022
small_height = 0.1875

tiered = (
    tiered
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(small_diameter / 2)
    .extrude(small_height)
)

# Export as STL

result = tiered.val()
result.exportStl("CoT_RS.stl")