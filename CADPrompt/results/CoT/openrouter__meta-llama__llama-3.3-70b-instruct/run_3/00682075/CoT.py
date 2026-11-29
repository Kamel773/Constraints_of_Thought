from cadquery import cq

cq = cq
# Create the base level rectangle
base = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.25)
# Create the second level rectangle
second_level = cq.Workplane("XY").rect(0.75 - 0.25, 0.5).extrude(0.25)
# Create the third level rectangle
third_level = cq.Workplane("XY").rect(0.75 - 0.25*2, 0.5).extrude(0.25)
# Create a compound of the three rectangles
profile = base.union(second_level).union(third_level)
# Translate the final position of the model
result = profile.translate((0.375, -0.25, -0.020659))
# Save the output as an STL file
result.val().exportStl("CoT.stl")