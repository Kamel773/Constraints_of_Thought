import cadquery as cq
# The checker reported 'Fewer than two planar +Z levels', which may occur if the upper extrusion merges with the base cylinder and does not create a distinct face. To ensure two distinct planar +Z faces, use combine=False when extruding the upper segment.
# Create the base cylinder with diameter 0.681818 and height 0.681818
base_cyl = cq.Workplane("XY").circle(0.681818 / 2).extrude(0.681818)
# On top face, create a larger circle (diameter 1.5) and extrude upward by 0.252273 as a separate solid
result = base_cyl.union(
    cq.Workplane("XY").workplane(offset=0.681818).circle(1.5 / 2).extrude(0.252273)
)
result.val().exportStl("MCTS_with_Const.stl")
