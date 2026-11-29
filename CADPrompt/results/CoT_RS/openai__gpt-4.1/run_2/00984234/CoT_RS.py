import cadquery as cq

# Parameters
total_length = 0.982759
rect_width = 0.124138
cut_length = 0.444828
extrude_height = 0.827586
z_adjust = 0.077586

# Start with main rectangle (create a Face by extruding small height)
sketch = (
    cq.Workplane("XY")
    .rect(total_length, rect_width)
    .extrude(0.01)  # Extrude a tiny amount to create a solid (face)
)

# Cut bottom left rectangle
sketch = (
    sketch
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(-0.5*(total_length - cut_length), -0.5*rect_width, 0))
    .rect(cut_length, rect_width)
    .cutBlind(-0.02)
)

# Cut bottom right rectangle
sketch = (
    sketch
    .faces('>Z')
    .workplane(centerOption='CenterOfBoundBox')
    .transformed(offset=(0.5*(total_length - cut_length), -0.5*rect_width, 0))
    .rect(cut_length, rect_width)
    .cutBlind(-0.02)
)

# Extrude the final 2D shape (subtract the thin starting thickness)
# FIX: After the cuts, faces('>Z').workplane() creates a new workplane but does not inherit any closed profile,
# so there are no pending wires to extrude. Solution: Use shell/offset or make the initial shape a face without thin extrude.
# Better: Start with a 2D sketch, do all subtractions, THEN extrude.

# REDESIGNED: Sketch the 2D profile first, then extrude all at once
profile = (
    cq.Workplane("XY")
    .rect(total_length, rect_width)
    .pushPoints([(-0.5*(total_length - cut_length), -0.5*rect_width), (0.5*(total_length - cut_length), -0.5*rect_width)])
    .rect(cut_length, rect_width)
)

solid = profile.extrude(extrude_height)

# Center along width (Y), adjust height (Z)
final = solid.translate((0, -rect_width/2, z_adjust))

# Export STL
final.val().exportStl("CoT_RS.stl")
