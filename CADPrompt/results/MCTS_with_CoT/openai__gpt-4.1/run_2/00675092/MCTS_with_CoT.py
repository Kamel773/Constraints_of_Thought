import cadquery as cq
base = 0.75
height = 0.75
thickness = 0.03
triangle_pts = [
    (0, 0, 0),
    (base, 0, 0),
    (0, 0, height)
]
result = (
    cq.Workplane("ZX", origin=(0, 0, 0))
    .polyline([(pt[0], pt[2]) for pt in triangle_pts])
    .close()
    .extrude(thickness, both=False)
)
result = result.translate((0, -thickness/2, 0))
result.val().exportStl("MCTS_with_CoT.stl")