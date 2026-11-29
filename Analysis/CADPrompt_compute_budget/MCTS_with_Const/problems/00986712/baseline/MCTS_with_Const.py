import cadquery as cq

length = 0.875
width = 0.15
fillet_radius = 0.25
extrude_height = 1.5
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_pad = -0.639071
y_edge = width / 2
wp = cq.Workplane("XY")
rect = wp.rect(length, width)
# Select the vertices by their coordinates tuple, not by string selector
vertices_to_fillet = [(-length/2, y_edge), (length/2, y_edge)]
sketch = rect.vertices(*vertices_to_fillet).fillet(fillet_radius)
solid = sketch.extrude(extrude_height)
hole_positions = [
    (-length/2 + hole_pad, hole_pad),
    (length/2 + hole_pad, hole_pad)
]
result = solid
for x, z in hole_positions:
    result = result.faces("<Y").workplane(centerOption="CenterOfMass").moveTo(x, z).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")