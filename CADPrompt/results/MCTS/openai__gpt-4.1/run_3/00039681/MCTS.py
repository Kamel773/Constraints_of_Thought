import cadquery as cq

# Define parameters
outer_diameter = 1.0  # Assume an arbitrary outer diameter (not specified, so use 1.0 units)
height1 = 0.242143     # Height of first segment
height2 = 0.321568     # Height of second segment
hole1_diameter = 0.332143
hole2_diameter = 0.728571

total_height = height1 + height2  # 0.563711 units

# Start modeling
# 1. Sketch the first pipe segment: OD 1.0, ID 0.332143, extrude height1
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(hole1_diameter / 2)
    .extrude(height1)
)

# 2. At the top face, sketch second pipe: OD 1.0, ID 0.728571, extrude height2
pipe = (
    pipe
    .faces("+Z")
    .workplane()
    .circle(outer_diameter / 2)
    .circle(hole2_diameter / 2)
    .extrude(height2)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")