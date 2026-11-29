import cadquery as cq

outer_dia = 1.5
thickness = 0.203459
height = 0.00656
inner_dia = outer_dia - 2 * thickness

# The 'extrude' method does not have a 'dir' keyword argument; to extrude along X, use 'workplane(offset=...)' or rotate the result if needed.
# Here, we extrude along Z as per default, then rotate the object to align extrusion with X, then translate.

result = (
    cq.Workplane('XY')
    .circle(outer_dia/2)
    .circle(inner_dia/2)
    .extrude(height, both=False)
    .rotate((0, 0, 0), (0, 1, 0), 90)  # Rotate extruded part from Z to X axis
    .translate((height/2, 0, 0))
)

result.val().exportStl('CoV.stl')