import cadquery as cq
# Dimensions
h1 = 0.248985  # Height of first cylinder
h2 = 0.220645  # Height of second cylinder
d1 = 0.192096  # Diameter of first cylinder
d2 = 0.13302   # Diameter of second cylinder
h3 = 0.070261  # Height of third cylinder
d3 = 0.250707  # Diameter of third cylinder
cut_dia = 0.098666  # Diameter of cut-out
cut_h = h1 + h2 + h3  # Height to cut through all
# Create first cylinder at origin
result = cq.Workplane('XY').circle(d1/2).extrude(h1)
# Create and attach second cylinder to base (bottom) of the first cylinder
result = result.union(
    cq.Workplane('XY').circle(d2/2).extrude(h2)
)
# Create and attach third cylinder to top of second cylinder
result = result.union(
    cq.Workplane('XY').workplane(offset=h1+h2).circle(d3/2).extrude(h3)
)
# Cut through-hole along central axis
result = result.cut(
    cq.Workplane('XY').circle(cut_dia/2).extrude(cut_h)
)
result.val().exportStl("MCTS_with_CoT.stl")