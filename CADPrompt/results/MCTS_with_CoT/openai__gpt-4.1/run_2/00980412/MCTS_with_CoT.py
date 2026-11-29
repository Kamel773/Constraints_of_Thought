import cadquery as cq

# Parameters
base = 0.037173
height = 0.759401
thickness = 0.015931
frame = 0.008  # Frame thickness (selected as 8mm for visible structure)
fillet_radius = 0.003  # Small radius for filleting outer edges

# Outer triangle points (right-angled at (0,0))
outer_pts = [
    (0, 0),
    (base, 0),
    (0, height),
    (0, 0)
]

# Inner triangle points, offset inwards by 'frame' (assuming base and height are much larger than frame)
# Calculate scale factors for inner triangle
scale_x = (base - frame) / base
scale_y = (height - frame) / height
inner_pts = [
    (frame, frame),  # right-angle vertex shifted inwards
    (base * scale_x, frame),  # base vertex shifted
    (frame, height * scale_y),  # height vertex shifted
    (frame, frame)
]

# Create the hollow right-angled triangle sketch
wp = cq.Workplane("XY")
profile = (
    wp.polyline(outer_pts)
      .close()
      .polyline(inner_pts[::-1]) # Reverse inner to maintain correct normal
      .close()
)

# Extrude to thickness
rack = profile.extrude(thickness)

# Fillet outer edges only (leave inside sharp for definition)
# Select only the external (largest) edges
rack = rack.edges("|Z and >Y or >X").fillet(fillet_radius)

rack.val().exportStl("MCTS_with_CoT.stl")