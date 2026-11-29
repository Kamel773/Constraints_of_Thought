import cadquery as cq
# Cylindrical ring parameters
outer_diameter = 1.5
height = 0.00656
subtract_amount = 0.203459
inner_diameter = outer_diameter - 2 * subtract_amount
# Create the ring as a hollow cylinder (tube)
ring = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .circle(inner_diameter / 2)
    .extrude(height)
)
# Rotate so axis aligns with x-axis
ring = ring.rotate((0, 0, 0), (0, 1, 0), 90)
result = ring
result.val().exportStl("MCTS_with_Const.stl")
