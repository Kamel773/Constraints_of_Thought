import cadquery as cq

# Parameters
cyl_diameter = 0.6
cyl_height = 1.5
rect_length = 0.235  # Along X
rect_width = cyl_diameter  # Along Y
rect_depth = 0.292  # Depth to cut down from top

# 1. Create a solid cylinder
cylinder = cq.Workplane("XY").circle(cyl_diameter / 2).extrude(cyl_height)

# 2. On the top face, sketch rectangle and 3. cut downward to form the slot
result = (
    cylinder
    .faces("+Z")
    .workplane()
    .center(0, 0)
    .rect(rect_length, rect_width, centered=True)
    .cutBlind(-rect_depth)
)

# Export to STL
result.val().exportStl("MCTS.stl")