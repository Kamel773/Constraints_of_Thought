import cadquery as cq

outer_diameter = 1.5
hole_reduction = 0.203459 * 2
inner_diameter = outer_diameter - hole_reduction
height = 0.00656

ring_2d = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
)
ring_3d = ring_2d.extrude(height)

# Reorient: align ring center with midpoint of its height and extrude along x-axis
# By default, extrude is along Z; to extrude along X, rotate the ring
ring_3d = ring_3d.rotate((0, 0, 0), (0, 1, 0), 90)

# Position so that the center of the ring aligns with midpoint of its height
ring_3d = ring_3d.translate((height / 2, 0, 0))

ring_3d.val().exportStl("MCTS_with_CoT.stl")