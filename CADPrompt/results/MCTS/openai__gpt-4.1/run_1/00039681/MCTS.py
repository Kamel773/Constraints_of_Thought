import cadquery as cq

# Parameters
outer_diameter = 1.0  # Arbitrary outer diameter for the pipe
height1 = 0.242143  # Height of first (narrow) section
height2 = 0.321568  # Height of second (wider hole) section
hole_dia1 = 0.332143  # Inner diameter for first half
hole_dia2 = 0.728571  # Inner diameter for second half

# 1. Sketch outer and inner circles for first half, and extrude
pipe = (
    cq.Workplane("XY")
    .circle(outer_diameter/2)  # Outer profile
    .circle(hole_dia1/2)       # Inner hole
    .extrude(height1)
)

# 2. At top face, sketch new concentric cross-section with larger inner hole, and extrude
pipe = (
    pipe
    .faces("+Z")
    .workplane()
    .circle(outer_diameter/2)
    .circle(hole_dia2/2)
    .extrude(height2)
)

# Export as STL
pipe.val().exportStl("MCTS.stl")