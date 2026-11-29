import cadquery as cq

# Parameters
length = 0.59437
width = 0.44577
height = 0.37148

# 1. Sketch rectangle on XY plane, centered at origin
# 2. Extrude upward to create prism
result = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width)
    .extrude(height)
)

# 3. Ensure the base is centered on the origin (already satisfied by default)

# Export to STL
result.val().exportStl("MCTS.stl")