import cadquery as cq

# Parameters
base_diameter = 0.567213
base_height = 0.5625
top_diameter = 0.266022
top_height = 0.1875

# Step 1: Create the base circle and extrude to form the main cylinder
result = (
    cq.Workplane("XY")
    .circle(base_diameter / 2)
    .extrude(base_height)
)

# Step 2 & 3: On the top face, sketch a smaller circle and extrude upward to form the tier
result = (
    result
    .faces("+Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(top_diameter / 2)
    .extrude(top_height)
)

# Export the object as STL
result.val().exportStl("Const.stl")