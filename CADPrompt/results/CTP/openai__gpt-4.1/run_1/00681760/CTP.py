import cadquery as cq

rect_length = 0.525
rect_width = 0.75
rect_height = 0.1125
trap_long_base = rect_length
trap_short_base = 0.3
trap_height = rect_height

# The 'center' argument is not available in cadquery.box()
# By default, .box() creates a box centered on the workplane origin
block = cq.Workplane('XY').box(rect_length, rect_width, rect_height)

trap_pts = [
    (-trap_long_base/2, trap_height/2),
    (trap_long_base/2, trap_height/2),
    (trap_short_base/2, -trap_height/2),
    (-trap_short_base/2, -trap_height/2)
]
trap_sketch = cq.Workplane('XZ').polyline(trap_pts).close()
trap_prism = trap_sketch.extrude(rect_width).translate((rect_length/2 - trap_short_base/2, 0, rect_height/2))

result = block.union(trap_prism)
result.val().exportStl('CTP.stl')