import cadquery as cq

# Parameters
town_outer = 1.5
frame_outer = 1.5
padding = 0.17649
height = 0.00265

# Calculate inner square size
town_inner = town_outer - 2 * padding

# Create outer square
frame = (
    cq.Workplane("XY")
    .rect(frame_outer, frame_outer)
    .rect(town_inner, town_inner)
    .extrude(height)
)

# Export to STL
frame.val().exportStl("CoT.stl")