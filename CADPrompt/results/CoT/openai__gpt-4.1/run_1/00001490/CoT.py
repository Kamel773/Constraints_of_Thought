import cadquery as cq

# Step 1: Create the main cylinder
outer_cylinder = cq.Workplane("XY").circle(0.75).extrude(0.48649)

# Step 2: Cut the central hole (diameter 0.243243243243244, so radius = 0.121621621621622)
result = outer_cylinder.cut(
    cq.Workplane("XY").circle(0.121621621621622).extrude(0.48649)
)

# Step 3: Export to STL
result.val().exportStl("CoT.stl")