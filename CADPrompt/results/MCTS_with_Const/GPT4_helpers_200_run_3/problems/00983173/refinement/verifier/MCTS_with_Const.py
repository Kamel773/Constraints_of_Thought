import cadquery as cq

SQUARE_SIZE = 1.3125
SQUARE_THICKNESS = 0.0625
HOLE_DIAM = 0.05
CYL_OUTER_DIAM = 1.0
CYL_INNER_DIAM = 0.9375
CYL_HEIGHT = 0.6875
Z_TRANSLATE = 0.03125

INSET = 0.1
half = SQUARE_SIZE / 2.0
positions = [
    ( half - INSET,  half - INSET),
    (-half + INSET,  half - INSET),
    (-half + INSET, -half + INSET),
    ( half - INSET, -half + INSET)
]

base = (
    cq.Workplane("XY")
    .rect(SQUARE_SIZE, SQUARE_SIZE)
    .extrude(SQUARE_THICKNESS)
)

base = (
    base.faces(">Z")
    .workplane()
    .pushPoints(positions)
    .hole(HOLE_DIAM)
)

cyl = (
    cq.Workplane("XY")
    .circle(CYL_OUTER_DIAM/2)
    .circle(CYL_INNER_DIAM/2)
    .extrude(CYL_HEIGHT)
)

assembly = base.union(cyl)

result = assembly.translate((0,0,Z_TRANSLATE))

result.val().exportStl("MCTS_with_Const.stl")
