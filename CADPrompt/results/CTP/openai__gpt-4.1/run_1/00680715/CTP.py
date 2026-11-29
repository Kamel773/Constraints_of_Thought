import cadquery as cq

d_outer = 1.5
h = 0.00656
d_inner = d_outer - 2 * 0.203459

# The 'extrude' method only takes 'both' argument, 'symmetric' is not a valid parameter
result = (
    cq.Workplane('YZ')
      .circle(d_outer / 2)
      .circle(d_inner / 2)
      .extrude(h, both=True)
)

result.val().exportStl('CTP.stl')