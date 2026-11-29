import cadquery as cq

# Parameters
d_outer = 0.533654
wall_thickness = 0.017308
height = 0.75
d_inner = d_outer - 2 * wall_thickness  # = 0.499038
base_hole_dia = 0.090144
base_hole_depth = 0.034616

# Step 1: Create hollow cylinder
result = (
    cq.Workplane("XY")
    .circle(d_outer / 2)
    .circle(d_inner / 2)
    .extrude(height)
)

# Step 2: Close bottom with a solid disk (thin cap)
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")  # Correct spelling & casing!
    .circle(d_outer / 2)
    .extrude(wall_thickness)
)

# Step 3: Cut a small hole in the bottom disk
result = (
    result
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(base_hole_dia, base_hole_depth)
)

# Export as STL
result.val().exportStl("MCTS.stl")