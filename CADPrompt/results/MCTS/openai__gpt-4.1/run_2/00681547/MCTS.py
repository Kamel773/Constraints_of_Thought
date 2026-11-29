import cadquery as cq

# Rectangle dimensions
length = 0.043025  # Along Y
width = 0.985934  # Along X (CadQuery default)

# Final top edge length and cut calculations
final_top_len = length - 1.19693  # May be negative, but will follow as given
cut_width = (width - 0.563939) / 2

# Rectangle corners (centered about (0, 0))
half_w = width / 2
half_l = length / 2

# Points for the irregular hexagon:
# Start at bottom left, go CCW
pts = [
    (-half_w, -half_l),                                     # Bottom left
    ( half_w, -half_l),                                     # Bottom right
    ( half_w, half_l),                                      # Top right before cut
    ( half_w - cut_width, half_l),                          # Start of right cut
    (-half_w + cut_width, half_l),                          # End of left cut
    (-half_w, half_l),                                      # Top left before cut
]

# For the cuts: move from top right to (half_w - cut_width, half_l),
# then straight across to (-half_w + cut_width, half_l), then to top left
# (so the top edge length is as desired)

# Build the hexagonal profile
profile = (
    cq.Workplane("XY")
      .polyline([
          pts[0], pts[1], pts[2], pts[3], pts[4], pts[5], pts[0]
      ])
      .close()
)

# Extrude the profile
solid = profile.extrude(1.39258)

# Ensure base is on XY plane (should be by default)

# Export as STL
solid.val().exportStl("MCTS.stl")