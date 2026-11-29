import cadquery as cq
outer_diameter = 1.5
height = 0.26068
hole_reduction = 0.013033
hole_diameter = outer_diameter - 2 * hole_reduction
result = (
    cq.Workplane('XY')
    .circle(outer_diameter / 2)
    .extrude(height)  # Removed the 'dir' argument; default is along Z
    .faces('>Z')      # Changed '>Y' to '>Z' since extrusion is along Z
    .workplane()
    .hole(hole_diameter, height)
)
result.val().exportStl('CTP.stl')