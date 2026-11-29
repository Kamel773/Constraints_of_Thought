import cadquery as cq

base_dia = 0.470339
base_h = 0.75
small_dia = 0.152542
small_h = 0.082627
smaller_dia = 0.075981
smaller_h = 0.190678
padding = 0.247881

offset_from_center = (base_dia/2) - padding - (small_dia/2)
y_offset = -offset_from_center

result = cq.Workplane("XY").circle(base_dia/2).extrude(base_h)

result = result.union(
    cq.Workplane("XY")
      .translate((0, y_offset, 0))
      .circle(small_dia/2)
      .extrude(small_h)
)

result = result.union(
    cq.Workplane("XY")
      .translate((0, y_offset, small_h))
      .circle(smaller_dia/2)
      .extrude(smaller_h)
)

result = result.rotate((0,0,0), (0,1,0), -90)

result.val().exportStl("MCTS_with_Const.stl")