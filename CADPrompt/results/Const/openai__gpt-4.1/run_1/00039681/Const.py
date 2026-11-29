import cadquery as cq

# Step 1: Define the overall height of the pipe
total_height = 0.56371

# Step 2: Height of the first (lower) pipe segment
first_segment_height = 0.242143

# Step 3: Height of the second (upper) pipe segment
second_segment_height = 0.321568  # total_height == first_segment_height + second_segment_height

# Step 4: Define the outer diameter (must be > 0.728571 for both holes)
outer_diameter = 1.0  # Chosen for clarity; must be > 0.728571
outer_radius = outer_diameter / 2

# Inner diameters
hole_diameter_lower = 0.332143
hole_radius_lower = hole_diameter_lower / 2
hole_diameter_upper = 0.728571
hole_radius_upper = hole_diameter_upper / 2

# Step 5-6: Sketch and extrude the lower pipe segment
pipe = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(first_segment_height)
)

# Step 7: Cut the smaller hole through the lower segment
pipe = (
    pipe
    .faces("<Z")
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter_lower, first_segment_height)
)

# Step 8-9: On top of the first segment, extrude the upper pipe segment
pipe = (
    pipe
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(outer_radius)
    .extrude(second_segment_height)
)

# Step 10: Cut the larger hole through the upper segment
pipe = (
    pipe
    .faces(">Z[-2]")  # This is the top face of the first segment (bottom of the second segment)
    .workplane(centerOption="CenterOfBoundBox")
    .hole(hole_diameter_upper, second_segment_height)
)

# Export
pipe.val().exportStl("Const.stl")