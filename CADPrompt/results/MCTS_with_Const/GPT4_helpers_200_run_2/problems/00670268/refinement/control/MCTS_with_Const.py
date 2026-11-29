import cadquery as cq

base_dia = 0.470339
base_h = 0.75
small_dia = 0.152542
small_h = 0.082627
smaller_dia = 0.075981
smaller_h = 0.190678
padding = 0.247881

offset_from_center = (base_dia / 2) - padding - (small_dia / 2)
y_offset = -offset_from_center

# Create base cylinder
result = cq.Workplane("XY").circle(base_dia / 2).extrude(base_h)

# Add second cylinder (protruding from base)
result = result.union(
    cq.Workplane("XY")
      .translate((0, y_offset, base_h))
      .circle(small_dia / 2)
      .extrude(small_h)
)

# Add third cylinder (on top of second, concentric)
result = result.union(
    cq.Workplane("XY")
      .translate((0, y_offset, base_h + small_h))
      .circle(smaller_dia / 2)
      .extrude(smaller_h)
)

# Rotate assembly by -90 degrees around Y axis
result = result.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_Const.stl")
