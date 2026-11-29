import cadquery as cq
# Dimensions (in inches)
inner_dia = 0.70248
pipe_height = 0.75
flange_outer_dia = 0.825
flange_thickness = 0.01125
# Create the main inner pipe (solid cylinder)
result = cq.Workplane('XY').circle(inner_dia/2).extrude(pipe_height)
# Create the thin flange at base (outer circle, thin extrusion)
flange = (
    cq.Workplane('XY')
    .circle(flange_outer_dia/2)
    .extrude(flange_thickness)
)
# Combine flange and pipe
result = flange.union(result)
# Hollow out the pipe by removing the center
result = result.faces('>Z').workplane(origin=(0,0,flange_thickness)).hole(inner_dia, pipe_height)
result.val().exportStl("MCTS_with_Const.stl")