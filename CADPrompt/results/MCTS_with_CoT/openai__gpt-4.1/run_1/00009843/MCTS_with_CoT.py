import cadquery as cq
import math
base_length = 1.40217
base_width = 0.062517
base_height = 0.75
second_length = 1.27174
second_width = 0.103421
second_height = 0.75
trap_base = 1.33696
trap_height = 0.75
trap_angle_deg = 72
trap_angle_rad = math.radians(trap_angle_deg)
trap_top = trap_base - 0.03
trap_depth = 0.75
result = cq.Workplane("XY").box(base_length, base_width, base_height)
second_z = base_height / 2 + second_height / 2
result = result.union(
    cq.Workplane("XY")
      .workplane(offset=second_z)
      .box(second_length, second_width, second_height)
)
trap_z = base_height + second_height / 2 + trap_height / 2
trap_profile = (
    cq.Workplane("XY")
      .workplane(offset=base_height + second_height)
      .polyline([
          (-trap_base / 2, -trap_height / 2),
          (trap_base / 2, -trap_height / 2),
          (trap_top / 2, trap_height / 2),
          (-trap_top / 2, trap_height / 2),
          (-trap_base / 2, -trap_height / 2)
      ])
      .close()
)
trap_solid = trap_profile.extrude(trap_depth, both=False)
result = result.union(
    trap_solid.translate((0, 0, trap_z - (base_height + second_height)))
)
result.val().exportStl("MCTS_with_CoT.stl")